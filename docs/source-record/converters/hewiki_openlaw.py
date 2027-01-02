#!/usr/bin/env python3
"""Turn the raw wiki markup of one page of the Open Law Book on Hebrew Wikisource into plain text.

  python3 -I hewiki_openlaw.py < page.wiki > text.txt

The first line is the name in the page's own heading, without the Hebrew and the civil year at its end; an empty line comes next.
A section template becomes "number. heading", a subsection template its numbers before the words, a link the words it shows.
Words that the page strikes out, such as a provision that a court annulled, stand in square brackets after "מחוק:".
A raised number is written after ^ and a lowered one after _, a formula as the page writes it, and an image as [תמונה].
The page's own table of contents is kept, so that its headings stand in the text twice.

Left out: the box with the history of publication and amendments, comments that are closed, categories, the notes of amendment beside a
heading, the older section numbers that some pages show, and links to other sites about the law.

The page sets notes of its editors among the words of the law, in grey. They are kept in two ways:
- a note that repairs the text itself stays in its place: signs without a word, such as a comma or a bracket that the
  publication left out, and letters within a word;
- any other note follows the text under the line "הערות", because some say how long a provision is in force. Each names the
  line it belongs to: the line of its own paragraph, or, where a paragraph holds nothing but the note, the line before it,
  which is the heading or the number of the provision that it speaks of. A note in the box with the history names the box.

It stops, and converts nothing, where the page does not begin as the pages of the Open Law Book do, lacks their category or
has a comment that is not closed. It does not recognise a page that shows a draft amendment among the words in force.
Standard library only; it makes no network request.
Decided by Claude 2027-01-02, pending Meng's review.
"""
import html
import re
import sys

VERSION = '1'
CATEGORY = '[[קטגוריה:בוט חוקים]]'
MARK = '\ue000'         # encloses the number of a footnote where it stood, until its line is known
BAR = '\ue001'          # a bar that is a word of the text and does not separate arguments
FORMULA = '\ue002'      # encloses the number of a formula, whose braces are not the wiki's

TEMPLATE = re.compile(r'\{\{([^{}]*)\}\}')
BOX = re.compile(r'\{\{ח:פתיח-התחלה\}\}(.*?)\{\{ח:סוגר\}\}', re.S)
TAGS = ('a|abbr|b|big|blockquote|br|caption|center|code|col|colgroup|dd|del|div|dl|dt|em|font|h[1-6]|hr|i|includeonly|ins|li|'
        'math|noinclude|nowiki|ol|onlyinclude|p|pre|ref|references|section|small|span|strong|sub|sup|table|tbody|td|tfoot|th|'
        'thead|tr|tt|u|ul|var')
TAG = re.compile(r'</?(?:' + TAGS + r')(?:\s[^<>]*)?/?>', re.I)
SETTING = re.compile(r'\s*(?:סוג|עוגן|אחר|תיקון|כנסת|בכנסת|ויקיפדיה|בוויקיפדיה|מאגר|יישור|רוחב|גודל|כיוון|צבע|color|style|class|link|dir|plain|width|align|colspan|rowspan)\s*=')
NUMBERED = re.compile(r'\s*(?:\d|תוכן|טקסט)\s*=\s*')
WORD = re.compile(r'[^\W_]')

NO_WORDS = {'ח:התחלה', 'ח:סוף', 'ח:סוגר', 'ח:מפריד', 'ח:מבוא', 'ח:פתיח-התחלה', 'ח:מאגר', 'ויקיפדיה', 'מאגר חקיקה',
            'חוקי ביטחון סוציאלי'}
SIGNS = {'=': '=', '@': '@', '!': BAR, 'ש': ' '}
FIRST_IS_A_SETTING = {'צבע גופן', 'עמודות'}


def arguments(body):
    """the parts of a template's body between bars; a bar inside [[ ]] separates nothing"""
    parts, depth, start = [], 0, 0
    for m in re.finditer(r'\[\[|\]\]|\|', body):
        if m.group() == '[[':
            depth += 1
        elif m.group() == ']]':
            depth = max(0, depth - 1)
        elif not depth:
            parts.append(body[start:m.start()])
            start = m.end()
    return parts + [body[start:]]


class Page:
    def __init__(self):
        self.notes = []
        self.formulas = []
        self.heading = ''

    def template(self, m):
        name, *args = arguments(m.group(1))
        name = name.strip()
        if name in SIGNS:
            return SIGNS[name]
        if name in NO_WORDS:
            return ''
        args = [NUMBERED.sub('', a, count=1) for a in args if not SETTING.match(a)]
        full = [a.strip() for a in args if a.strip()]
        if name in ('ח:סעיף', 'ח:סעיף*'):
            return '\n' + '. '.join(a.strip() for a in args[:2] if a.strip()) + '\n'
        if re.fullmatch(r'ח:ת+', name):
            return '\n' + ' '.join(full) + (' ' if name != 'ח:ת' else '')
        if name.startswith('ח:קטע'):        # an anchor, the heading, a note of amendment
            heading = args[1] if len(args) > 1 else (args[0] if args else '')
            return '\n' + heading + '\n'
        if name == 'ח:כותרת':
            self.heading = self.heading or ''.join(args[:1])
            return '\n' + (args[0] if args else '') + '\n'
        if name in ('ח:חיצוני', 'ח:פנימי'):
            return args[1] if len(args) > 1 else ''.join(args)      # a third part is shown only when pointed at
        if name == 'ח:תיבה':
            return ' '.join(args[:2])
        if name == 'ח:הערה':
            self.notes.append(' '.join(args))
            return f'{MARK}{len(self.notes) - 1}{MARK}'
        if name == 'שבר' and len(full) == 2:
            return '/'.join(full)
        if name in FIRST_IS_A_SETTING:
            args = args[1:]
        shown = [a for a in args if not a.strip().startswith('http')]
        return ' '.join(shown or args)

    def formula(self, m):
        self.formulas.append(' '.join(m.group(1).split()))
        return f' {FORMULA}{len(self.formulas) - 1}{FORMULA} '

    def written(self, text):
        """the formulas back in their places"""
        return re.sub(f'{FORMULA}(\\d+){FORMULA}', lambda m: self.formulas[int(m.group(1))], text)

    def expand(self, text):
        text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
        text = re.sub(r'<math[^<>]*>(.*?)</math>', self.formula, text, flags=re.S)
        while True:
            new = TEMPLATE.sub(self.template, text)
            if new == text:
                return text
            text = new


def struck(m):
    words = m.group(1).strip()
    return f' [מחוק: {words}] ' if WORD.search(re.sub(f'{MARK}\\d+{MARK}', '', words)) else ''


def raised(sign):
    def write(m):
        words = TAG.sub('', m.group(1)).strip()
        return sign + (words if re.fullmatch(r'[−–+-]?\w*', words) else f'({words})') if words else ''
    return write


def plain(text):
    """links, tags and signs of emphasis out; the footnotes' marks stay"""
    text = re.sub(r'\[\[קטגוריה:[^\]]*\]\]', '', text)
    text = re.sub(r'\[\[(?:קובץ|תמונה|File|Image):[^\]]*\]\]', ' [תמונה] ', text)
    text = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', text)
    text = re.sub(r'<wbr\s*/?>', '', text)
    text = re.sub(r'<sup>((?:(?!</?sup>).)*)</sup>', raised('^'), text)
    text = re.sub(r'<sub>((?:(?!</?sub>).)*)</sub>', raised('_'), text)
    text = re.sub(r'<(?:s|strike)>(.*?)</(?:s|strike)>', struck, text, flags=re.S)
    text = re.sub(r'\^(\w+)((?:\s|<[^<>]*>|&\w+;)*[⁄/](?:\s|<[^<>]*>|&\w+;)*)_(\w+)', r' \1 ⁄ \3 ', text)     # a fraction
    text = html.unescape(TAG.sub(' ', text)).replace('\xa0', ' ')
    return text.replace("'''", '').replace("''", '').replace(BAR, '|')


def bare(text):
    """the marks out; one space between words, no empty lines"""
    text = re.sub(f'{MARK}\\d+{MARK}', '', text)
    return re.sub(r'[ \t]+', ' ', re.sub(r'\n\s*\n+', '\n', text)).strip()


def repairs(note, before, after):
    """a note that mends the text where it stands: signs without a word, or letters that join the word beside them"""
    if not WORD.search(note):
        return True
    return not re.search(r'\s', note) and bool(
        (note[0].isalpha() and before[-1:].isalpha()) or (note[-1].isalpha() and after[:1].isalpha()))


def line_of(text, m):
    """the number of the line, in bare(text), of the paragraph in which the mark m stands"""
    start = text.rfind('\n', 0, m.start()) + 1
    end = text.find('\n', m.end())
    paragraph = text[start:end if end >= 0 else len(text)]
    if bare(paragraph):
        return bare(text[:start] + 'x').count('\n') + 1
    return bare(text[:start]).count('\n') + 1


def convert(downloads):
    """downloads: one body, the page's raw markup as bytes. Returns the text with LF line ends."""
    if len(downloads) != 1:
        raise ValueError('one page at a time')
    markup = downloads[0].decode('utf-8').replace('\r\n', '\n')
    if CATEGORY not in markup or not markup.lstrip('\ufeff \n').startswith('{{ח:התחלה}}'):
        raise ValueError('not a page of the Open Law Book: its first template or its category is missing')
    if '<!--' in re.sub(r'<!--.*?-->', '', markup, flags=re.S):
        raise ValueError('a comment is not closed, so it is not known where the text goes on')

    page = Page()
    text = page.written(plain(page.expand(BOX.sub('', markup, count=1))))
    if not page.heading:
        raise ValueError('the page has no heading template')
    name = bare(plain(page.heading))
    name = re.sub(r',\s*ה?תש[א-ת״"׳\']*\s*[–-]\s*\d{4}\s*$', '', name)

    def mended(m):
        words = page.written(plain(page.notes[int(m.group(1))]))
        before, after = text[:m.start()], text[m.end():m.end() + 1]
        return words if MARK not in words and repairs(words, before, after) else m.group()

    text = re.sub(f'{MARK}(\\d+){MARK}', mended, text)
    listed = []

    def note(number, where):
        words = page.written(plain(page.notes[number]))
        if bare(words):
            listed.append(f'{where}: ' + bare(words).replace('\n', ' '))
        for inner in re.finditer(f'{MARK}(\\d+){MARK}', words):
            note(int(inner.group(1)), where)

    for m in re.finditer(f'{MARK}(\\d+){MARK}', text):
        note(int(m.group(1)), f'לשורה {line_of(text, m) + 2}')     # the name and the empty line are lines 1 and 2
    box = BOX.search(markup)
    if box:
        history = Page()
        words = history.expand(box.group(1))
        page = history
        for m in re.finditer(f'{MARK}(\\d+){MARK}', words):
            note(int(m.group(1)), 'לתיבת הפרסום')
    out = name + '\n\n' + bare(text) + '\n'
    if listed:
        out += '\nהערות\n' + '\n'.join(listed) + '\n'
    return out


if __name__ == '__main__':
    sys.stdout.buffer.write(convert([sys.stdin.buffer.read()]).encode('utf-8'))
