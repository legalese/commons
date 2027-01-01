#!/usr/bin/env python3
"""Which edition or commencement each dated arm of an encoding rests on, and which arms cannot be tied.  A report.

  python3 -I docs/source-record/dated_arms.py                    a summary and one table for each file, as markdown
  python3 -I docs/source-record/dated_arms.py --tsv FILE         also one line for each arm

A dated arm is a comparison of the rules' effective date (`RULES EFFECTIVE DATE`, or a name that only stands for it)
with a day.  It is tied only where the L4 written at that day names a record (or the instrument that is the record's
own) and that record, or its list of editions, gives the same day.  A day that is only equal to one in a record is shown
as such and is not tied.  The L4 is read as text and not parsed: README.md, section 13, says what that misses.

Decided by Claude 2027-01-02, pending Meng's review.  It writes nothing into the tree, makes no network request and
exits 0 whatever it finds; any other status is a fault in the script.  Standard library only.
"""
import argparse
import bisect
import collections
import datetime
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)        # python3 -I leaves the script's folder off the path
sys.dont_write_bytecode = True
import report as R              # noqa: E402

BUILTIN = 'RULES EFFECTIVE DATE'
TIED, SAME_DAY, NOT_TIED = 'tied', 'same day only', 'not tied'
# Comparisons, as words.  The value is the one to print when the rules date stands on the other side.
COMPARE = {'AT LEAST': 'AT MOST', 'AT MOST': 'AT LEAST', 'LESS THAN': 'GREATER THAN', 'GREATER THAN': 'LESS THAN',
           'BELOW': 'ABOVE', 'ABOVE': 'BELOW', 'EQUALS': 'EQUALS',
           '>=': '<=', '<=': '>=', '<': '>', '>': '<', '=': '='}
ARITHMETIC = ('PLUS', 'MINUS', 'TIMES', 'DIVIDED', 'MODULO', '+', '-', '*', '/')
WRAPPERS = ('(', ')', 'OF', 'DATE_SERIAL', 'Date to days')
IN_FORCE_PHRASE = re.compile(r'\b(?:comes?|came) into (?:operation|force) on\s+', re.I)
# A record's keys that give a day, and what the day is.  `covers.from` of a bundle is the first day the document covers.
DAY_KEYS = [(['in_force.on', 'commenced', 'effective_date', 'applicable_from', 'in_force_from'], 'commencement'),
            (['edition.from', 'edition_date', 'version_date', 'listed_version', 'consolidation_from', 'currency_start', 'compilation_date'], 'edition'),
            (['covers.from'], 'first day covered')]
# An instrument's own number, as a record's title or citation writes it and as the L4 may write it.
INSTRUMENT = re.compile(r'\b\d+/\d{4}/[A-Z]+\d*\b|\bS \d+/\d{4}\b|\((?:EU|EC|EEC)\) (?:No )?\d+/\d+\b'
                        r'|\bAct \d+ of \d{4}\b|\bRel\. \d+-\d+\b')


# ----------------------------------------------------------------------------------------------
# Reading L4 as text
# ----------------------------------------------------------------------------------------------
Tok = collections.namedtuple('Tok', 'text line name col')   # name: True for a back-ticked identifier
TOKEN = re.compile(r'`(?P<tick>[^`\n]*)`|"(?:\\.|[^"\\\n])*"|(?P<num>\d+(?:\.\d+)?)|(?P<word>[^\W\d][\w\']*)|(?P<sym>[<>=]=|=>|\S)')


def code_lines(text):
    """The lines with comments, annotations and strings blanked; line and column numbers are kept."""
    out, depth = [], 0
    for line in text.split('\n'):
        kept, i, quoted, tick = [], 0, False, False
        while i < len(line):
            two = line[i:i + 2]
            if depth:
                depth += 1 if two == '{-' else -1 if two == '-}' else 0
                step = 2 if two in ('{-', '-}') else 1
                kept.append(' ' * step)
                i += step
                continue
            c = line[i]
            if not tick and c == '"':
                quoted = not quoted
            elif not quoted and c == '`':
                tick = not tick
            if not quoted and not tick:
                if two == '--':
                    break
                if two == '{-':
                    depth, i = 1, i + 2
                    kept.append('  ')
                    continue
                if c == '@':                # @ref, @nlg and the rest run to the end of the line
                    break
            kept.append(c)
            i += 1
        out.append(re.sub(r'"(?:\\.|[^"\\])*"', lambda m: '"' + ' ' * (len(m.group(0)) - 2) + '"', ''.join(kept)))
    return out


def tokens(lines):
    """The tokens.  A `^` repeats the token that starts in its column on the line of code above, as L4's own lexer reads it."""
    out, above = [], {}
    for n, line in enumerate(lines, 1):
        here = {}
        for m in TOKEN.finditer(line):
            tick = m.group('tick')
            t = Tok(m.group(0) if tick is None else tick, n, tick is not None, m.start())
            if t.text == '^' and not t.name and t.col in above:
                t = above[t.col]._replace(line=n)
            here[t.col] = t
            out.append(t)
        above = here or above
    return out


def join_operators(toks):
    """AT LEAST, AT MOST, LESS THAN and GREATER THAN become one token."""
    out = []
    for t in toks:
        if out and not t.name and not out[-1].name and f'{out[-1].text} {t.text}' in COMPARE:
            out[-1] = out[-1]._replace(text=f'{out[-1].text} {t.text}')
        else:
            out.append(t)
    return out


def iso(y, m, d):
    try:
        return datetime.date(int(y), int(m), int(d)).isoformat()
    except ValueError:
        return None


def literal_at(toks, i):
    """-> (iso, index after) for `Date d m y` or `YMD y m d` at i, else None."""
    if i + 3 < len(toks) and toks[i].text in ('Date', 'YMD') and not toks[i].name \
            and all(t.text.isdigit() for t in toks[i + 1:i + 4]):
        a, b, c = (t.text for t in toks[i + 1:i + 4])
        day = iso(c, b, a) if toks[i].text == 'Date' else iso(a, b, c)
        return (day, i + 4) if day else None
    return None


class Module:
    """One .l4 file: its tokens, the names it gives to days, and its imports."""

    def __init__(self, path, text):
        self.path = path
        self.raw = text.split('\n')
        self.code = code_lines(text)
        self.toks = join_operators(tokens(self.code))
        self.imports = [m.group(1) or m.group(2) for m in
                        (re.match(r'IMPORT\s+(?:`([^`]+)`|([\w\'-]+))', line) for line in self.code) if m]
        # days: {name: {(day, line)}}; named: every other definition; local: a name defined inside a statement
        self.days, self.named, self.aliases, self.local = collections.defaultdict(set), {}, {}, {}
        # top-level statements start in the first column; each is a run of lines
        starts = [n for n, line in enumerate(self.code, 1) if line[:1] not in ('', ' ', '\t')]
        self.starts = starts or [1]
        defined = set()
        for i, t in enumerate(self.toks):
            if t.text in ('MEANS', 'IS') and not t.name and i:
                self._definition(i, defined)

    def names_before(self, i):
        """The names defined by the MEANS or IS at i: the first of its statement and any AKA."""
        first = self.statement_start(self.toks[i].line)
        j = i
        while j and self.toks[j - 1].line >= first:
            j -= 1
        head = self.toks[j:i]
        while head and head[0].text in ('DECIDE', 'GIVETH', 'GIVEN', 'A', 'AN', 'DATE', 'BOOLEAN') and not head[0].name:
            head = head[1:]
        return [head[0].text] + [head[k + 1].text for k, t in enumerate(head[:-1]) if t.text == 'AKA' and not t.name] if head else []

    def statement_start(self, line):
        """The line the statement holding `line` starts on; a GIVETH or GIVEN line belongs to what follows it."""
        k = bisect.bisect_right(self.starts, line) - 1
        return self.starts[max(k, 0)]

    def is_probe(self, line):
        """Whether the line belongs to an #EVAL, #ASSERT or other directive."""
        return self.code[self.statement_start(line) - 1].startswith('#')

    def _definition(self, i, defined):
        line = self.toks[i].line
        first = self.statement_start(line)
        names = self.names_before(i)
        if not names or self.is_probe(line) \
                or self.toks[i].text == 'IS' and self.code[first - 1][:6] not in ('DECIDE', 'GIVETH'):
            return
        after = self.toks[i + 1:i + 2]
        found = literal_at(self.toks, i + 1)
        end = found[1] if found else i + 2
        # the expression stops here: nothing follows, or what follows is on a new line and starts something new
        alone = end >= len(self.toks) or self.toks[end].line > self.toks[end - 1].line \
            and (self.code[self.toks[end].line - 1][:1] not in (' ', '\t') or self._ends(end))
        if first in defined:                            # a later MEANS or IS of the statement: a WHERE, or a field
            if self.toks[i].text == 'MEANS':
                self.local[first, self.toks[i - 1].text] = found[0] if found and alone else None
            return
        defined.add(first)
        for name in names:
            if found and alone:
                self.days[name].add((found[0], line))
            elif after and after[0].text == BUILTIN and alone:
                self.aliases[name] = line
            else:
                self.named[name] = line

    def _ends(self, j):
        """Whether the token at j starts something new, and not the rest of the expression before it."""
        t = self.toks[j]
        return t.text in ('GIVETH', 'GIVEN', 'DECIDE', 'ASSUME', 'DECLARE', '§', '#')

    def evidence(self, line):
        """What the encoding writes at a line: the statement it is in, and the comments and annotations above it."""
        first = self.statement_start(line)
        k = first - 1                                   # 0-based index of the line above is k - 1
        while k > 0 and (self.raw[k - 1].startswith(('--', '@', 'GIVETH', 'GIVEN'))):
            k -= 1
        return '\n'.join(self.raw[k:line])

    def own_words(self, line):
        """The line itself and any comments directly above it: what is written for one arm of several."""
        k = line - 1
        while k > 0 and self.raw[k - 1].lstrip().startswith('--'):
            k -= 1
        return '\n'.join(self.raw[k:line])

    def parameters(self, line):
        """-> (the GIVEN names that are dates, how many GIVEN names there are) of the statement holding `line`."""
        first = self.statement_start(line)
        k = first
        while k > 1 and self.code[k - 2].startswith(('GIVEN', 'GIVETH', ' ', '\t')):
            k -= 1
        block = '\n'.join(self.code[k - 1:line])
        given = re.findall(r'(?:GIVEN\s+|^\s+)`?([^`\n]+?)`?\s+IS\s+(?:A|AN)\s+([^\W\d]\w*)', block, re.M)
        return {name for name, kind in given if kind == 'DATE'}, len(given)


def load_modules(root, files):
    """-> (the files of every folder where some .l4 file names the date, how many .l4 files there are)."""
    texts = {}
    for f in files:
        if f.startswith('subjects/') and f.endswith('.l4'):
            with open(os.path.join(root, f), encoding='utf-8', errors='replace') as fh:
                texts[f] = fh.read()
    folders = {os.path.dirname(f) for f, text in texts.items() if BUILTIN in text}
    return {f: Module(f, text) for f, text in texts.items() if os.path.dirname(f) in folders}, len(texts)


def closure(modules, path, seen_before={}):
    """-> (the module and everything it imports from its own folder, the imports not found there)."""
    if (id(modules), path) in seen_before:
        return seen_before[id(modules), path]
    seen, queue, missing = [], [path], set()
    while queue:
        p = queue.pop(0)
        if p in seen:
            continue
        seen.append(p)
        for name in modules[p].imports:
            q = f'{os.path.dirname(p)}/{name}.l4'
            if q in modules:
                queue.append(q)
            else:
                missing.add(name)
    seen_before[id(modules), path] = [modules[p] for p in seen], missing
    return seen_before[id(modules), path]


# ----------------------------------------------------------------------------------------------
# The arms
# ----------------------------------------------------------------------------------------------
Arm = collections.namedtuple('Arm', 'path line op written day day_path day_line why_no_day')


def skip(toks, i, step):
    while 0 <= i < len(toks) and toks[i].text in WRAPPERS:
        i += step
    return i


def other_side(toks, i):
    """The comparison a rules date at token i takes part in -> (operator, operand index, step), or None."""
    for step in (1, -1):
        j = skip(toks, i + step, step)
        if 0 <= j < len(toks) and toks[j].text in COMPARE and not toks[j].name:
            k = skip(toks, j + step, step)
            if 0 <= k < len(toks):
                return (toks[j].text if step == 1 else COMPARE[toks[j].text]), k, step
    return None


NO_DAY = 'the day is not a literal or a name defined as one'


def resolve(mods, module, name, line):
    """-> (day, path of the definition, its line, why there is no day)."""
    key = module.statement_start(line), name
    if key in module.local:
        day = module.local[key]
        return day, module.path, line, None if day else NO_DAY
    found = [(day, m.path, n) for m in mods for day, n in sorted(m.days.get(name, ()))]
    if not found:
        return None, module.path, line, NO_DAY
    if len({day for day, _, _ in found}) > 1 or any(name in m.named for m in mods):
        return None, module.path, line, 'the name of the day is defined more than once, and not always as the same day'
    return (*found[0], None)


def operand(mods, module, k, step, line):
    """-> (what is written, day, path of the definition, its line, why there is no day)."""
    toks = module.toks
    if step == -1 and k >= 3 and literal_at(toks, k - 3):
        k -= 3                                          # `Date d m y` read from its end
    found = literal_at(toks, k)
    after = skip(toks, found[1] if found else k + 1, 1)
    before = skip(toks, k - 1, -1)
    sums = [toks[j] for j in (after, before) if 0 <= j < len(toks)]
    if any(t.text in ARITHMETIC and not t.name for t in sums):
        written = f'a sum with {found[0] if found else toks[k].text}'
        return written, None, module.path, line, 'the day is the result of a sum'
    if found:
        return f'the literal {found[0]}', found[0], module.path, line, None
    return (toks[k].text, *resolve(mods, module, toks[k].text, line))


def find_arms(modules):
    """-> (arms, other reads, comparators, reading files)."""
    arms, other, comparators = [], [], {}
    reading = {}
    for path in sorted(modules):
        mods, _ = closure(modules, path)
        readers = {BUILTIN} | {a for m in mods for a in m.aliases}
        here = [i for i, t in enumerate(modules[path].toks) if t.text in readers]
        if here:
            reading[path] = here
    for path, here in reading.items():
        module = modules[path]
        mods, _ = closure(modules, path)
        for i in here:
            t = module.toks[i]
            if t.text in module.aliases and module.aliases[t.text] == t.line:
                continue                                # the name being defined
            if module.aliases and t.text == BUILTIN and any(line == t.line for line in module.aliases.values()):
                other.append((path, t.line, 'defines a name that stands for the rules date'))
                continue
            if module.is_probe(t.line):
                other.append((path, t.line, 'a test or probe (#EVAL, #ASSERT or another directive)'))
                continue
            found = other_side(module.toks, i)
            if not found:
                other.append((path, t.line, 'no comparison beside it (arithmetic, an argument or a stored value)'))
                continue
            op, k, step = found
            dates, inputs = module.parameters(t.line)
            if module.toks[k].text in dates:
                start = module.statement_start(t.line)
                names = module.names_before(next((j for j, u in enumerate(module.toks) if u.line >= start and not u.name
                                                  and u.text == ('IS' if module.code[start - 1].startswith('DECIDE') else 'MEANS')), i))
                if inputs == 1 and names and names[0] not in dates:
                    for name in names:
                        comparators[path, name] = op
                    other.append((path, t.line, f'a function, `{names[0]}`, that compares the rules date with the day it is given; its calls are the arms'))
                else:
                    other.append((path, t.line, 'a function that compares the rules date with one of its inputs, and has several or is '
                                  'written after one; its calls are NOT listed'))
                continue
            written, day, day_path, day_line, why = operand(mods, module, k, step, t.line)
            arms.append(Arm(path, t.line, op, written, day, day_path, day_line, why))
    for (home, name), op in comparators.items():
        for path in sorted(modules):
            module = modules[path]
            mods, _ = closure(modules, path)
            if home not in [m.path for m in mods]:
                continue
            for i, t in enumerate(module.toks):
                if t.text != name or i + 1 >= len(module.toks):
                    continue
                nxt = module.toks[i + 1]
                if module.is_probe(t.line) or nxt.text in ('MEANS', 'IS', 'AKA') or module.toks[i - 1].text == 'AKA':
                    continue                            # the definition itself
                if nxt.text in module.parameters(t.line)[0]:
                    if i + 2 >= len(module.toks) or module.toks[i + 2].text not in ('MEANS', 'IS'):
                        other.append((path, t.line, f'calls `{name}` with an input of its own; the calls of this function are NOT listed'))
                    continue
                written, day, day_path, day_line, why = operand(mods, module, skip(module.toks, i + 1, 1), 1, t.line)
                arms.append(Arm(path, t.line, op, written, day, day_path, day_line, why))
                reading.setdefault(path, [])
    arms.sort(key=lambda a: (a.path, a.line, a.written))
    return arms, sorted(other), comparators, reading


# ----------------------------------------------------------------------------------------------
# The records
# ----------------------------------------------------------------------------------------------
Record = collections.namedtuple('Record', 'path id names days')      # days: [(iso, kind, key)]


def own_number(raw):
    for key in ('title', 'citation'):
        value = raw.get(key)
        m = INSTRUMENT.search(value) if isinstance(value, str) else None
        if m:
            return m.group(0)
    return None


def record_days(raw):
    days = []
    for keys, kind in DAY_KEYS:
        for key in keys:
            value = R.get(raw, key)
            parsed = R.parse_date(value) if isinstance(value, str) else None
            # A document that covers one day only is a copy taken that day, and no edition began on it.
            if parsed and parsed[0] == 'bare' and not (key == 'covers.from' and value == R.get(raw, 'covers.to')):
                days.append((parsed[1], kind, key))
    exceptions = R.get(raw, 'in_force.exceptions')
    for item in exceptions if isinstance(exceptions, list) else []:
        if isinstance(item, dict) and isinstance(item.get('on'), str):
            days.append((item['on'], f'commencement of {item.get("provision")}', 'in_force.exceptions'))
    words = raw.get('in_force')
    # A sentence that also names another instrument may be giving that instrument's day, so it is not read.
    if isinstance(words, str) and set(INSTRUMENT.findall(words)) <= {own_number(raw)}:
        for m in IN_FORCE_PHRASE.finditer(words):
            found = R.dates_in(words[m.end():m.end() + 30])
            if found and found[0][0] == 0:
                days.append((found[0][2], 'commencement', 'in_force'))
    listed = raw.get('edition_list')
    if isinstance(listed, dict):
        for item in listed.get('editions') or []:
            if isinstance(item, dict) and isinstance(item.get('from'), str):
                days.append((item['from'], 'listed edition', 'edition_list'))
    return days


def make_record(path, rec_id, raw):
    names = []
    if re.search(r'\d', rec_id):
        names.append(rec_id)
    if own_number(raw):
        names.append(own_number(raw))
    return Record(path, rec_id, tuple(names), tuple(record_days(raw)))


def load_records(root, files):
    """-> {subject folder: [Record]}."""
    out = collections.defaultdict(list)
    for f in files:
        if not f.startswith('subjects/'):
            continue
        try:
            if f.endswith('.meta.json'):
                raw = R.read_json_object(root, f)
                out[R.subject_of(f)].append(make_record(f, os.path.basename(f)[:-len('.meta.json')], raw))
            elif f.endswith('/source-bundle.json'):
                for doc in R.read_json_object(root, f).get('documents') or []:
                    if isinstance(doc, dict) and isinstance(doc.get('id'), str):
                        out[R.subject_of(f)].append(make_record(f'{f}#{doc["id"]}', doc['id'], doc))
        except ValueError:
            continue                # report.py lists the files that cannot be read
    return out


def records_for(root, records, path):
    """The records of the file's subject, and of the subjects its encoding says it quotes."""
    subjects = [R.subject_of(path)]
    parts = path.split('/')
    if 'encodings' in parts:
        enc = '/'.join(parts[:parts.index('encodings') + 2]) + '/encoding.json'
        if os.path.isfile(os.path.join(root, enc)):
            try:
                data = R.read_json_object(root, enc)
            except ValueError:
                data = {}
            subjects += [s for s in data.get('quoted_subjects') or [] if isinstance(s, str)]
            subjects += [R.subject_of(e['record']) for e in data.get('source_records') or []
                         if isinstance(e, dict) and isinstance(e.get('record'), str)]
    return [r for s in dict.fromkeys(subjects) for r in records.get(s, [])]


def names_it(text, record):
    return any(re.search(r'(?<![\w.-])' + re.escape(n) + r'(?![\w-]|\.\w)', text) for n in record.names)


# What an arm that is not tied lacks, and so what would have to be filled in.
LACKS = {'day': 'no record of the subject gives the day; to fill: the day, in a record, if it is a commencement or edition day',
         'name': 'a record gives the day and the L4 does not name it; to fill: the name of the record in the L4, if the arm does rest on it',
         'record': 'the subject has no source record; to fill: the record',
         'literal': 'the L4 does not write the day as a date; to fill: nothing in the records',
         'named day': 'the record named gives no commencement or edition day; to fill: that day, in the record',
         'other day': 'the record named gives another day; to fill: this day, in the record, if the source gives it'}


def tie(modules, arm, records, alone=True):
    """-> (state, words, what it lacks: a key of LACKS, or None).  `alone`: the statement holds no other arm, so what is written above it is about this one."""
    if arm.day is None:
        return NOT_TIED, arm.why_no_day, 'literal'
    module = modules[arm.path]
    text = '\n'.join([module.evidence(arm.line) if alone else module.own_words(arm.line), arm.written])
    if (arm.day_path, arm.day_line) != (arm.path, arm.line):
        text += '\n' + modules[arm.day_path].evidence(arm.day_line)
    if not records:
        return NOT_TIED, 'the subject has no source record', 'record'
    same = [(r, kind, key) for r in records for day, kind, key in r.days if day == arm.day]
    named = [r for r in records if names_it(text, r)]
    tied = [(r, kind, key) for r, kind, key in same if r in named]
    if tied:
        return TIED, '; '.join(dict.fromkeys(f'{kind} {arm.day}, `{r.id}` ({key})' for r, kind, key in tied)), None
    if same:
        return SAME_DAY, 'not tied: the L4 does not name the record; the same day is ' + \
            '; '.join(dict.fromkeys(f'{kind}, `{r.id}` ({key})' for r, kind, key in same)), 'name'
    if named:
        gives = sorted({f'{day} ({kind}, `{r.id}`)' for r in named for day, kind, _ in r.days})
        ids = ', '.join(f'`{r.id}`' for r in named)
        return NOT_TIED, f'the record named ({ids}) gives ' + (', '.join(gives[:4]) if gives else 'no commencement or edition day'), 'other day' if gives else 'named day'
    return NOT_TIED, 'no record of the subject gives this day as a commencement or an edition', 'day'


def run(root):
    files = R.list_files(root)
    modules, total = load_modules(root, files)
    records = load_records(root, files)
    arms, other, comparators, reading = find_arms(modules)
    held = collections.Counter((a.path, modules[a.path].statement_start(a.line)) for a in arms)
    rows = [(arm, *tie(modules, arm, records_for(root, records, arm.path),
                       held[arm.path, modules[arm.path].statement_start(arm.line)] == 1)) for arm in arms]
    # names defined, in a file with arms, by a statement that holds one: a branch on such a name elsewhere is not listed
    tests = collections.defaultdict(set)
    for arm in arms:
        module = modules[arm.path]
        first = module.statement_start(arm.line)
        tests[arm.path] |= {name for name, line in module.named.items() if module.statement_start(line) == first}
    gates = []
    for path, module in modules.items():
        if path in reading:
            continue
        used = {t.text for t in module.toks if t.name}
        if any(used & tests.get(m.path, set()) for m in closure(modules, path)[0]):
            gates.append(path)
    # the kinds of day that the records of each subject with an arm give, to say which kind is missing altogether
    kinds = {}
    for arm in arms:
        kinds.setdefault(R.subject_of(arm.path), set()).update(
            kind.split(' of ')[0] for r in records_for(root, records, arm.path) for _, kind, _ in r.days)
    return {'rows': rows, 'kinds': kinds, 'other': other, 'reading': reading, 'gates': sorted(gates), 'modules': total,
            'mentions': sum(1 for m in modules.values() if any(BUILTIN in line for line in m.raw)),
            'through_import': sorted(p for p in reading if not any(BUILTIN in line for line in modules[p].code))}


def lacking(data):
    """What the arms that are not tied lack, most first, with the days and subjects it concerns."""
    groups = collections.defaultdict(list)
    for arm, _, _, lack in data['rows']:
        if lack:
            groups[lack].append(arm)
    total = sum(map(len, groups.values()))
    if not total:
        return []
    out = ['', '## What the arms that are not tied lack', '',
           f'{total} arms are not tied.  One day can serve many arms, so fill first what the top rows name.', '',
           '| arms | what is lacking, and what to fill | subject: days (arms) |', '|---|---|---|']
    for lack, arms in sorted(groups.items(), key=lambda g: (-len(g[1]), g[0])):
        where = []
        for subject, n in collections.Counter(R.subject_of(a.path) for a in arms).most_common():
            days = collections.Counter(a.day for a in arms if a.day and R.subject_of(a.path) == subject)
            where.append(f'{subject}: ' + (', '.join(f'{d} ({k})' for d, k in days.most_common()) or f'no day written ({n})'))
        out.append(f'| {len(arms)} | {LACKS[lack]} | {"; ".join(where)} |')
    absent = [a for lack in ('day', 'named day', 'other day') for a in groups[lack]]
    no_kind = {kind: sum(kind not in data['kinds'][R.subject_of(a.path)] for a in absent) for kind in ('commencement', 'edition')}
    listed = sum('listed edition' in data['kinds'][R.subject_of(a.path)] for a in absent)
    return out + ['', f'Of the {len(absent)} arms whose subject has a record that does not give the day, {no_kind["commencement"]} are in a subject '
                  f'where no record gives any commencement day, {no_kind["edition"]} in one where no record gives any edition day, and '
                  f'{len(absent) - listed} in one where no record has a list of editions.  '
                  'The first day that a bundle says its document covers is counted as neither a commencement nor an edition day here.']


def render(data):
    rows, reading = data['rows'], data['reading']
    count = collections.Counter(state for _, state, _, _ in rows)
    out = ['# Dated arms', '',
           f'{data["modules"]} .l4 files under subjects/; {data["mentions"]} name `{BUILTIN}` somewhere; '
           f'{len(reading)} read it in code, {len(data["through_import"])} of them only through a name imported from another file.',
           f'{len(rows)} arms: {count[TIED]} tied, {count[SAME_DAY]} not tied (a record has the same day and is not named), '
           f'{count[NOT_TIED]} not tied for another reason.',
           f'{len(data["other"])} other reads are not arms.  {len(data["gates"])} files that do not read the date use a '
           'name defined by an arm, and their branches are not listed.',
           'The L4 was read as text, not parsed (README.md, section 13).'] + lacking(data)
    for path in sorted(reading):
        mine = [(a, s, w) for a, s, w, _ in rows if a.path == path]
        others = [(line, why) for p, line, why in data['other'] if p == path]
        out += ['', f'## {path}', '']
        if mine:
            out += ['| line | the rules date | day | result | how, or why not |', '|---|---|---|---|---|']
            out += [f'| {a.line} | {a.op} {a.written.replace("|", "/")} | {a.day or "?"} | {s} | {w} |' for a, s, w in mine]
        else:
            out.append('No arm.')
        if others:
            out += [''] + [f'- line {line}: {why}' for line, why in others]
    return '\n'.join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', default='.')
    ap.add_argument('--tsv')
    a = ap.parse_args(argv)
    if not os.path.isdir(a.root):
        print(f'dated_arms.py: --root {a.root!r} is not a folder', file=sys.stderr)
        return 2
    data = run(a.root)
    if a.tsv:
        with open(a.tsv, 'w', encoding='utf-8') as fh:
            for arm, state, words, _ in data['rows']:
                fh.write('\t'.join([arm.path, str(arm.line), arm.op, arm.written, arm.day or '', state, words]) + '\n')
    text = render(data)
    print(text)
    summary = os.environ.get('GITHUB_STEP_SUMMARY')
    if summary:
        with open(summary, 'a', encoding='utf-8') as fh:
            fh.write(text + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
