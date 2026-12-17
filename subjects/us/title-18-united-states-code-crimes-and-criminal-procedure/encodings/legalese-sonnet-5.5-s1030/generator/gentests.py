#!/usr/bin/env python3
"""Generates the seven test modules s1030-test-*.l4 of this encoding, one folder up from here.

Run:  python3 -I generator/gentests.py        (from the encoding's folder; it rewrites s1030-test-*.l4 in place)

The expected values are the tables below, typed by hand from the text of 18 U.S.C. 1030 (the lines quoted above each group of
assertions in the generated files); nothing in this file calls l4.
Two things in the c4 file are rules written in Python and not tables: which harm factors are met for a United States prosecution and for a
private claimant (`in_c`, `in_g`), and which paragraph follows (c)(4)(A), (B) and (G). They are the same reading of the text as the encoding's, typed
a second time by the same reader, so they are not an independent check (NOTES.md says an independent test pass was not run).
The `@@Q n m@@` lines below are expanded into `-- src:N | text` quote lines by srcrefs.py, so that the quotation is copied and never retyped.
"""
import pathlib, subprocess
OUT = pathlib.Path(__file__).resolve().parent.parent
RAW = OUT / "../../registers/source-bundle/usc18.txt"

def expand(text):
    lines = []
    for ln in text.split("\n"):
        if ln.startswith("@@Q ") and ln.endswith("@@"):
            n, m = ln[4:-2].split()
            q = subprocess.run(["python3", "-I", str(OUT / "srcrefs.py"), "quote", str(RAW), n, m], check=True, capture_output=True, text=True).stdout
            lines.append(q.rstrip("\n"))
        else:
            lines.append(ln)
    return "\n".join(lines)

R = "`the readings I take`"
G = "`the (g) readings I take`"

def para(p, years):
    t = "`any term of years or for life`" if years is None else f"(`not more than` {years})"
    return f"`a penalty under` `{p}` {t}"

NONE_CARVE = "`no penalty is set` `the use-of-computer carve-out of (a)(4) applies, so there is no offence under (a)(4)`"
NONE_CONSP = "`no penalty is set` `a conspiracy is named by no paragraph of (c)`"
NOCIVIL = "`no civil action may be maintained`"
ECON = "`economic damages only, and injunctive relief or other equitable relief`"
FULL = "`compensatory damages of every kind, and injunctive relief or other equitable relief`"

def quiet(off): return f"(`a quiet charge under` `{off}`)"
def info(c, dollars):
    d = dollars if dollars.startswith("(`information worth`") else f"(`information worth` {dollars})"
    return f"(`the charge with information` {c} {d})"
def info_rec(c, rec): return f"(`the charge with information` {c} {rec})"
def after(c): return f"(`the charge after a federal conviction` {c})"
def harm(c, h): return f"(`the charge with harm` {c} {h})"
def bodily(c, b): return f"(`the charge with bodily harm` {c} {b})"
def form(c, f): return f"(`the charge as` {c} `{f}`)"
def use(c, u): return f"(`the charge with use` {c} {u})"
def pen(c, r=R): return f"`the penalty for the charge` {c} {r}"
def eqp(c, p, years, r=R): return f"#ASSERT {pen(c, r)} EQUALS {para(p, years)}"
def purpose(*bits):
    names = ["comm", "gain", "crim", "tort", "const", "us", "state"]
    vals = ["TRUE" if n in bits else "FALSE" for n in names]
    return "(`Information obtained` OF 0, (`Purpose of the offence` OF " + ", ".join(vals) + "))"

HEAD = """IMPORT `s1030-nouns`
IMPORT `s1030-fixtures`
{imports}
"""

def write(name, imports, body):
    imp = "\n".join(f"IMPORT `{i}`" for i in imports)
    (OUT / f"{name}.l4").write_text(expand(HEAD.format(imports=imp) + "\n" + body.strip("\n") + "\n"))

# ----------------------------------------------------------------------------------------------------------------------
# 1. The three $5,000 comparators
# ----------------------------------------------------------------------------------------------------------------------
b = []
b.append("§ `The three $5,000 comparators of 1030, each at $4,999.99, $5,000 and $5,000.01`\n")
b.append("""
-- Expected values are from the text. "not more than $5,000" is AT MOST, "exceeds $5,000" is GREATER THAN, "at least $5,000" is AT LEAST.
-- The three sit in different places and say three different things, so a comparator copied from one place to another is a bug.
""")
b.append("§§ `(a)(4): the use of the computer is worth not more than $5,000 in any 1-year period`\n")
b.append("@@Q 5204 5204@@")
for v, carve in [("4999.99", "TRUE"), ("5000", "TRUE"), ("5000.01", "FALSE")]:
    b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` (`only the use of the computer, worth` {v}) {R} EQUALS {carve}")
for v, expected in [("4999.99", NONE_CARVE), ("5000", NONE_CARVE), ("5000.01", para("(c)(3)(A)", 5))]:
    b.append(f"#ASSERT {pen(use(quiet('(a)(4)'), f'(`only the use of the computer, worth` {v})'))} EQUALS {expected}")
b.append("-- The carve-out needs both the object of the fraud and the thing obtained to be only the use: with either not so, it does not apply, even at $100.")
b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` (`Use of the computer` OF FALSE, TRUE, 100, 100) {R} EQUALS FALSE")
b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` (`Use of the computer` OF TRUE, FALSE, 100, 100) {R} EQUALS FALSE")
b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` (`Use of the computer` OF TRUE, TRUE, 100, 100) {R} EQUALS TRUE")
b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` `more than the use of the computer` {R} EQUALS FALSE")

b.append("\n§§ `(c)(2)(B)(iii): the value of the information obtained exceeds $5,000`\n")
b.append("@@Q 5227 5227@@")
for v, expected, f in [("4999.99", para("(c)(2)(A)", 1), "FALSE"), ("5000", para("(c)(2)(A)", 1), "FALSE"), ("5000.01", para("(c)(2)(B)", 5), "TRUE")]:
    c = f"(`the charge with information` {quiet('(a)(2)')} (`information worth` {v}))"
    b.append(f"#ASSERT `(c)(2)(B)(iii): the value of the information obtained exceeds $5,000` {c} EQUALS {f}")
    b.append(f"#ASSERT {pen(c)} EQUALS {expected}")

b.append("\n§§ `(c)(4)(A)(i)(I): loss aggregating at least $5,000`\n")
b.append("@@Q 5235 5235@@")
for v, f, pb, pa, g_ok in [("4999.99", "FALSE", para("(c)(4)(G)", 1), para("(c)(4)(G)", 1), "FALSE"),
                           ("5000", "TRUE", para("(c)(4)(A)", 5), para("(c)(4)(B)", 10), "TRUE"),
                           ("5000.01", "TRUE", para("(c)(4)(A)", 5), para("(c)(4)(B)", 10), "TRUE")]:
    h = f"(`harm of loss` {v})"
    b.append(f"#ASSERT `factor (I): loss aggregating at least $5,000` {h} TRUE EQUALS {f}")
    b.append(f"#ASSERT `factor (I): loss aggregating at least $5,000` {h} FALSE EQUALS {f}")
    b.append(f"#ASSERT {pen(harm(quiet('(a)(5)(B)'), h))} EQUALS {pb}")
    b.append(f"#ASSERT {pen(harm(quiet('(a)(5)(A)'), h))} EQUALS {pa}")
    cl = f"(`a claim by an individual with damage, about` {h})"
    b.append(f"#ASSERT `the conditions of (g) other than the time limit are met` {cl} {G} EQUALS {g_ok}")
    b.append(f"#ASSERT `the relief available under (g), apart from the time limit` {cl} {G} EQUALS {NOCIVIL if g_ok == 'FALSE' else ECON}")
b.append("\n§§ `(a)(4): \"in any 1-year period\" is the 1-year period of greatest use, or the whole course of conduct (F10)`\n")
b.append("@@Q 5204 5204@@")
RW = "`the readings with the whole course of conduct for (a)(4)`"
b.append("-- A use worth $5,000 in its busiest 1-year period and $20,000 over the whole course of conduct: inside the carve-out on the first reading, outside it on the second.")
U1 = "(`only the use of the computer, worth` 5000 20000)"
b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` {U1} {R} EQUALS TRUE")
b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` {U1} {RW} EQUALS FALSE")
b.append(f"#ASSERT {pen(use(quiet('(a)(4)'), U1))} EQUALS {NONE_CARVE}")
b.append(f"#ASSERT {pen(use(quiet('(a)(4)'), U1), RW)} EQUALS {para('(c)(3)(A)', 5)}")
b.append("-- At the edge, on each figure: the whole-course reading compares the total, the other reading the busiest period.")
for v, carve in [("4999.99", "TRUE"), ("5000", "TRUE"), ("5000.01", "FALSE")]:
    b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` (`only the use of the computer, worth` 0 {v}) {RW} EQUALS {carve}")
    b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` (`only the use of the computer, worth` 0 {v}) {R} EQUALS TRUE")
    b.append(f"#ASSERT `the use-of-computer carve-out of (a)(4) applies` (`only the use of the computer, worth` {v} {v}) {RW} EQUALS {carve}")
write("s1030-test-comparators", ["s1030-a-offences", "s1030-harm-factors", "s1030-c-penalties", "s1030-g-civil-action"], "\n".join(b))

# ----------------------------------------------------------------------------------------------------------------------
# 2. An (a)(2) first offence
# ----------------------------------------------------------------------------------------------------------------------
b = []
b.append("§ `(a)(2): a first offence, and the three ways to (c)(2)(B)`\n")
b.append("""
-- A first offence under (a)(2), with no commercial purpose and no criminal purpose: 1 year, or 5 years if (i), (ii) or (iii).
-- Each of (i), (ii) and (iii) alone is enough, and each leaf of each list is tested alone.
""")
b.append("@@Q 5223 5224@@")
c0 = quiet("(a)(2)")
b.append(eqp(info(c0, "(`information worth` 5000)"), "(c)(2)(A)", 1))
b.append(eqp(info(c0, "(`information worth` 5000.01)"), "(c)(2)(B)", 5))
b.append(eqp(c0, "(c)(2)(A)", 1))
b.append("\n§§ `(i) commercial advantage or private financial gain`\n")
b.append("@@Q 5225 5225@@")
for bits, exp in [(("comm",), 5), (("gain",), 5), (("comm", "gain"), 5)]:
    c = info_rec(c0, purpose(*bits))
    b.append(eqp(c, "(c)(2)(B)", exp))
    b.append(f"#ASSERT `(c)(2)(B)(i): committed for commercial advantage or private financial gain` {c} EQUALS TRUE")
b.append(f"#ASSERT `(c)(2)(B)(i): committed for commercial advantage or private financial gain` {c0} EQUALS FALSE")
b.append("\n§§ `(ii) in furtherance of a criminal or tortious act in violation of the Constitution or laws`\n")
b.append("@@Q 5226 5226@@")
for act in ("crim", "tort"):
    for src in ("const", "us", "state"):
        c = info_rec(c0, purpose(act, src))
        b.append(eqp(c, "(c)(2)(B)", 5))
        b.append(f"#ASSERT `(c)(2)(B)(ii): in furtherance of a criminal or tortious act in violation of the Constitution or laws` {c} EQUALS TRUE")
b.append("-- An act with no source of law, and a source of law with no act, are not (ii): each list needs a member.")
for bits in [("crim",), ("tort",), ("const",), ("us",), ("state",), ("crim", "tort"), ("const", "us", "state")]:
    c = info_rec(c0, purpose(*bits))
    b.append(eqp(c, "(c)(2)(A)", 1))
    b.append(f"#ASSERT `(c)(2)(B)(ii): in furtherance of a criminal or tortious act in violation of the Constitution or laws` {c} EQUALS FALSE")
b.append("\n§§ `(iii) the value of the information obtained exceeds $5,000, alone`\n")
b.append("@@Q 5227 5227@@")
b.append(eqp(info(c0, "(`information worth` 100000)"), "(c)(2)(B)", 5))
b.append("\n§§ `(c)(2)(B) is for (a)(2) alone`\n")
b.append("@@Q 5224 5224@@")
for off in ("(a)(3)", "(a)(6)"):
    c = info(quiet(off), "(`information worth` 100000)")
    b.append(eqp(c, "(c)(2)(A)", 1))
write("s1030-test-a2", ["s1030-e-definitions", "s1030-harm-factors", "s1030-a-offences", "s1030-c-penalties"], "\n".join(b))

# ----------------------------------------------------------------------------------------------------------------------
# 3. The prior-conviction branches, and attempts and conspiracies
# ----------------------------------------------------------------------------------------------------------------------
b = []
b.append("§ `The prior-conviction branches of (c)(1), (c)(2), (c)(3) and (c)(4), and (b)`\n")
b.append("""
-- "after a conviction for another offense under this section" is an input. With it, the paragraph is the other limb of the same pair.
-- A harm that makes (a)(5)(A) a (c)(4)(B) offence is used below where the paragraph depends on it.
""")
HARM = "(`harm of protected computers` 10)"
rows = [
 ("(c)(1): (a)(1)", "5220 5221", quiet("(a)(1)"), "(c)(1)(A)", 10, "(c)(1)(B)", 20),
 ("(c)(2): (a)(2)", "5223 5228", quiet("(a)(2)"), "(c)(2)(A)", 1, "(c)(2)(C)", 10),
 ("(c)(2): (a)(3)", "5223 5228", quiet("(a)(3)"), "(c)(2)(A)", 1, "(c)(2)(C)", 10),
 ("(c)(2): (a)(6)", "5223 5228", quiet("(a)(6)"), "(c)(2)(A)", 1, "(c)(2)(C)", 10),
 ("(c)(3): (a)(4)", "5230 5231", quiet("(a)(4)"), "(c)(3)(A)", 5, "(c)(3)(B)", 10),
 ("(c)(3): (a)(7)", "5230 5231", quiet("(a)(7)"), "(c)(3)(A)", 5, "(c)(3)(B)", 10),
 ("(c)(4): (a)(5)(A), with a harm", "5242 5246", harm(quiet("(a)(5)(A)"), HARM), "(c)(4)(B)", 10, "(c)(4)(C)", 20),
 ("(c)(4): (a)(5)(A), with no harm", "5245 5246", quiet("(a)(5)(A)"), "(c)(4)(G)", 1, "(c)(4)(C)", 20),
 ("(c)(4): (a)(5)(B), with a harm", "5233 5246", harm(quiet("(a)(5)(B)"), HARM), "(c)(4)(A)", 5, "(c)(4)(C)", 20),
 ("(c)(4): (a)(5)(B), with no harm", "5245 5246", quiet("(a)(5)(B)"), "(c)(4)(G)", 1, "(c)(4)(C)", 20),
 ("(c)(4): (a)(5)(C)", "5248 5249", quiet("(a)(5)(C)"), "(c)(4)(G)", 1, "(c)(4)(D)", 10),
]
for title, rng, c, p1, y1, p2, y2 in rows:
    b.append(f"§§ `{title}`\n")
    a, z = rng.split()
    b.append(f"@@Q {a} {z}@@")
    b.append(eqp(c, p1, y1))
    b.append(eqp(after(c), p2, y2))
b.append("\n§§ `(e)(10): what counts as a conviction`\n")
b.append("@@Q 5286 5286@@")
base = quiet("(a)(1)")
def st(years, unauth, exceeds):
    t = "`any term of years or for life`" if years is None else f"(`not more than` {years})"
    return f"(`a conviction under the law of a State` OF {t}, {unauth}, {exceeds})"
b.append("-- A federal conviction counts; a State conviction counts if punishable by MORE THAN 1 year and an element is unauthorized access or exceeding authorized access.")
b.append(eqp(f"(`the charge after` {base} `a conviction for another offence under this section`)", "(c)(1)(B)", 20))
for years, ua, ex, exp in [(2, "TRUE", "FALSE", ("(c)(1)(B)", 20)), (2, "FALSE", "TRUE", ("(c)(1)(B)", 20)), (2, "TRUE", "TRUE", ("(c)(1)(B)", 20)),
                           (1.5, "TRUE", "FALSE", ("(c)(1)(B)", 20)), (None, "TRUE", "FALSE", ("(c)(1)(B)", 20)),
                           (1, "TRUE", "FALSE", ("(c)(1)(A)", 10)), (0.5, "TRUE", "TRUE", ("(c)(1)(A)", 10)),
                           (2, "FALSE", "FALSE", ("(c)(1)(A)", 10)), (None, "FALSE", "FALSE", ("(c)(1)(A)", 10))]:
    b.append(eqp(f"(`the charge after` {base} {st(years, ua, ex)})", exp[0], exp[1]))
b.append("-- A conviction does not count unless the offence occurs after it: a conviction that comes later is not a conviction \"after\" which the offence occurs.")
b.append(eqp(f"(`the charge before` {base} `a conviction for another offence under this section`)", "(c)(1)(A)", 10))
b.append(eqp(f"(`the charge before` {base} {st(2, 'TRUE', 'FALSE')})", "(c)(1)(A)", 10))
b.append(eqp(f"(`the charge before` {base} `no earlier conviction`)", "(c)(1)(A)", 10))
b.append("\n§§ `(b): an attempt is punished as the offence, and so is a conspiracy on the reading that it is`\n")
b.append("@@Q 5217 5217@@")
A, C = "an attempt to commit it under (b)", "a conspiracy to commit it under (b)"
for off, p, y in [("(a)(1)", "(c)(1)(A)", 10), ("(a)(2)", "(c)(2)(A)", 1), ("(a)(4)", "(c)(3)(A)", 5), ("(a)(5)(C)", "(c)(4)(G)", 1)]:
    b.append(eqp(form(quiet(off), A), p, y))
    b.append(eqp(form(quiet(off), C), p, y))
    b.append(f"#ASSERT {pen(form(quiet(off), C), '`the readings with no punishment for a conspiracy`')} EQUALS {NONE_CONSP}")
    b.append(f"#ASSERT {pen(form(quiet(off), A), '`the readings with no punishment for a conspiracy`')} EQUALS {para(p, y)}")
    b.append(f"#ASSERT {pen(quiet(off), '`the readings with no punishment for a conspiracy`')} EQUALS {para(p, y)}")
b.append("-- An attempt at an (a)(5)(B) offence that would, if completed, have caused a harm is a (c)(4)(A) offence: the harm is read as if completed.")
b.append(eqp(form(harm(quiet("(a)(5)(B)"), HARM), A), "(c)(4)(A)", 5))
b.append(eqp(form(after(quiet("(a)(2)")), A), "(c)(2)(C)", 10))
b.append("\n§§ `(e)(10): a State conviction \"for another offense under this section\" (F9)`\n")
b.append("@@Q 5286 5286@@")
RS = "`the readings with a State conviction not counting`"
b.append("-- A State conviction that (e)(10) counts is, at FALSE, still not a conviction for another offense under this section; a federal conviction is, at both values.")
b.append(eqp(f"(`the charge after` {base} {st(2, 'TRUE', 'FALSE')})", "(c)(1)(B)", 20))
b.append(eqp(f"(`the charge after` {base} {st(2, 'TRUE', 'FALSE')})", "(c)(1)(A)", 10, RS))
b.append(eqp(f"(`the charge after` {base} {st(None, 'FALSE', 'TRUE')})", "(c)(1)(A)", 10, RS))
b.append(eqp(f"(`the charge after` {base} `a conviction for another offence under this section`)", "(c)(1)(B)", 20, RS))
b.append(eqp(after(quiet("(a)(5)(A)")), "(c)(4)(C)", 20, RS))
b.append(eqp(f"(`the charge after` {quiet('(a)(5)(C)')} {st(2, 'TRUE', 'FALSE')})", "(c)(4)(G)", 1, RS))
b.append(eqp(f"(`the charge after` {quiet('(a)(5)(C)')} {st(2, 'TRUE', 'FALSE')})", "(c)(4)(D)", 10))
write("s1030-test-prior", ["s1030-e-definitions", "s1030-harm-factors", "s1030-a-offences", "s1030-c-penalties"], "\n".join(b))

# ----------------------------------------------------------------------------------------------------------------------
# 4. (c)(4): harm factors, serious bodily injury and death
# ----------------------------------------------------------------------------------------------------------------------
b = []
b.append("§ `(c)(4): the six harm factors, serious bodily injury and death`\n")
b.append("""
-- Each factor alone, for (c)(4)(A) (an (a)(5)(B) offence, 5 years), (c)(4)(B) (an (a)(5)(A) offence, 10 years) and the factor itself; then none.
-- Each leaf of each list inside a factor is tested alone, and with its partner list empty. A harm factor has no effect on an (a)(5)(C) offence.
""")
def med(mod=0, imp=0, pmod=0, pimp=0, exam=0, diag=0, treat=0, care=0, n=1):
    v = lambda x: "TRUE" if x else "FALSE"
    return f"(`Medical harm` OF {v(mod)}, {v(imp)}, {v(pmod)}, {v(pimp)}, {v(exam)}, {v(diag)}, {v(treat)}, {v(care)}, {n})"
def gov(by=0, forr=0, just=0, dfn=0, sec=0):
    v = lambda x: "TRUE" if x else "FALSE"
    return f"(`Government computer harm` OF {v(by)}, {v(forr)}, {v(just)}, {v(dfn)}, {v(sec)})"
def pub(h=0, s=0):
    v = lambda x: "TRUE" if x else "FALSE"
    return f"(`Public harm` OF {v(h)}, {v(s)})"

# (name, harm expression, factor function, met, in (I)-(V) for (g))
factor = {
 "I": "`factor (I): loss aggregating at least $5,000`",
 "II": "`factor (II): medical examination, diagnosis, treatment or care`",
 "III": "`factor (III): physical injury to any person`",
 "IV": "`factor (IV): a threat to public health or safety`",
 "V": "`factor (V): damage affecting a Government computer`",
 "VI": "`factor (VI): damage affecting 10 or more protected computers`",
}
cases = []  # (title, harm, {factor: bool}, quote range)
cases.append(("none of the factors", "`no harm`", {}, "5234 5240"))
cases.append(("(I) loss of 5000", "(`harm of loss` 5000)", {"I"}, "5235 5235"))
cases.append(("(I) loss of 3000 and related-course loss of 2000: for the United States, the aggregate counts both", "(`harm of loss and related loss` 3000 2000)", {"I*"}, "5235 5235"))
cases.append(("(I) related-course loss of 5000 alone", "(`harm of loss and related loss` 0 5000)", {"I*"}, "5235 5235"))
cases.append(("(I) 4999.99 and related-course loss of 0.01", "(`harm of loss and related loss` 4999.99 0.01)", {"I*"}, "5235 5235"))
cases.append(("(I) 4999.99 and related-course loss of 0", "(`harm of loss and related loss` 4999.99 0)", set(), "5235 5235"))
cases.append(("(II) a modification of a medical examination of 1 individual", f"(`harm of medical` {med(mod=1, exam=1)})", {"II"}, "5236 5236"))
for nm, kw in [("modification", dict(mod=1)), ("impairment", dict(imp=1)), ("potential modification", dict(pmod=1)), ("potential impairment", dict(pimp=1))]:
    for on, ow in [("medical examination", dict(exam=1)), ("diagnosis", dict(diag=1)), ("treatment", dict(treat=1)), ("care", dict(care=1))]:
        kk = dict(kw); kk.update(ow)
        cases.append((f"(II) {nm} of {on}", f"(`harm of medical` {med(**kk)})", {"II"}, "5236 5236"))
cases.append(("(II) an effect but no thing affected", f"(`harm of medical` {med(mod=1)})", set(), "5236 5236"))
cases.append(("(II) a thing affected but no effect", f"(`harm of medical` {med(exam=1)})", set(), "5236 5236"))
cases.append(("(II) every effect and thing, but of 0 individuals", f"(`harm of medical` {med(mod=1, exam=1, n=0)})", set(), "5236 5236"))
cases.append(("(II) of 2 individuals", f"(`harm of medical` {med(imp=1, care=1, n=2)})", {"II"}, "5236 5236"))
cases.append(("(III) physical injury to any person", "`harm of physical injury`", {"III"}, "5237 5237"))
cases.append(("(IV) a threat to public health", f"(`harm of public` {pub(h=1)})", {"IV"}, "5238 5238"))
cases.append(("(IV) a threat to public safety", f"(`harm of public` {pub(s=1)})", {"IV"}, "5238 5238"))
for by, forr in [(1, 0), (0, 1), (1, 1)]:
    for j, d, s in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        nm = f"(V) {'used by' if by else ''}{' and ' if by and forr else ''}{'used for' if forr else ''} an entity of the United States Government, in furtherance of {'the administration of justice' if j else 'national defense' if d else 'national security'}"
        cases.append((nm, f"(`harm of government` {gov(by, forr, j, d, s)})", {"V"}, "5239 5239"))
cases.append(("(V) damage affecting a Government computer, in furtherance of nothing listed", f"(`harm of government` {gov(by=1)})", set(), "5239 5239"))
cases.append(("(V) a purpose listed, but no Government computer", f"(`harm of government` {gov(just=1)})", set(), "5239 5239"))
cases.append(("(VI) 9 protected computers", "(`harm of protected computers` 9)", set(), "5240 5240"))
cases.append(("(VI) 10 protected computers", "(`harm of protected computers` 10)", {"VI"}, "5240 5240"))
cases.append(("(VI) 11 protected computers", "(`harm of protected computers` 11)", {"VI"}, "5240 5240"))

for title, h, met, rng in cases:
    a, z = rng.split()
    b.append(f"§§ `{title}`\n")
    b.append(f"@@Q {a} {z}@@")
    crim_met = bool(met)   # for the United States prosecuting, (I*) counts, and any other factor counts
    # which factors are met when the proceeding is by the United States (criminal), and in (g) by someone else
    in_c = crim_met
    in_g = any(m in met for m in ("I", "II", "III", "IV", "V"))   # (I*) does not count for a private claimant; (VI) is not a gate factor
    for name in ("I", "II", "III", "IV", "V", "VI"):
        if name == "I":
            exp_us = ("I" in met) or ("I*" in met)
            exp_priv = "I" in met
            b.append(f"#ASSERT {factor[name]} {h} TRUE EQUALS {'TRUE' if exp_us else 'FALSE'}")
            b.append(f"#ASSERT {factor[name]} {h} FALSE EQUALS {'TRUE' if exp_priv else 'FALSE'}")
        else:
            b.append(f"#ASSERT {factor[name]} {h} EQUALS {'TRUE' if name in met else 'FALSE'}")
    b.append(f"#ASSERT `the offence caused a harm provided in subclauses (I) through (VI)` {h} EQUALS {'TRUE' if in_c else 'FALSE'}")
    b.append(eqp(harm(quiet("(a)(5)(B)"), h), "(c)(4)(A)" if in_c else "(c)(4)(G)", 5 if in_c else 1))
    b.append(eqp(harm(quiet("(a)(5)(A)"), h), "(c)(4)(B)" if in_c else "(c)(4)(G)", 10 if in_c else 1))
    b.append(eqp(harm(quiet("(a)(5)(C)"), h), "(c)(4)(G)", 1))
    cl = f"(`a claim by an individual with damage, about` {h})"
    b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {cl} {G} EQUALS {'TRUE' if in_g else 'FALSE'}")

b.append("\n§§ `(c)(4)(E) and (F): serious bodily injury and death`\n")
b.append("@@Q 5251 5252@@")
A5 = quiet("(a)(5)(A)")
for nm in ("serious bodily injury attempted", "serious bodily injury knowingly caused", "serious bodily injury recklessly caused"):
    b.append(eqp(bodily(A5, f"`{nm}`"), "(c)(4)(E)", 20))
for nm in ("death attempted", "death knowingly caused", "death recklessly caused"):
    b.append(eqp(bodily(A5, f"`{nm}`"), "(c)(4)(F)", None))
b.append("-- Neither: an (a)(5)(A) offence with no harm is (c)(4)(G).")
b.append(eqp(bodily(A5, "`no bodily harm`"), "(c)(4)(G)", 1))
b.append("-- (E) and (F) beat (B) and (C): \"except as provided in subparagraphs (E) and (F)\".")
b.append(eqp(bodily(harm(A5, HARM), "`serious bodily injury knowingly caused`"), "(c)(4)(E)", 20))
b.append(eqp(bodily(harm(A5, HARM), "`death knowingly caused`"), "(c)(4)(F)", None))
b.append(eqp(bodily(after(A5), "`serious bodily injury knowingly caused`"), "(c)(4)(E)", 20))
b.append(eqp(bodily(after(A5), "`death recklessly caused`"), "(c)(4)(F)", None))
b.append("-- Serious bodily injury and death together: (E) and (F) are both met and the text does not say which governs (finding), so the reading decides.")
b.append(eqp(bodily(A5, "`serious bodily injury and death`"), "(c)(4)(F)", None))
b.append(eqp(bodily(A5, "`serious bodily injury and death`"), "(c)(4)(E)", 20, "`the readings with the lesser term governing`"))
b.append("-- (E) and (F) are about conduct in violation of (a)(5)(A) alone: (a)(5)(B) and (a)(5)(C) offences are untouched by them.")
b.append(eqp(bodily(harm(quiet("(a)(5)(B)"), HARM), "`death knowingly caused`"), "(c)(4)(A)", 5))
b.append("-- Serious bodily injury or death that the offender knowingly or recklessly causes is \"physical injury to any person\", factor (III): an (a)(5)(B) offence")
b.append("-- that caused it is a (c)(4)(A) offence with nothing else said; an offender who only attempts to cause it has caused no injury, and factor (III) does not hold.")
for nm in ("serious bodily injury knowingly caused", "serious bodily injury recklessly caused", "death knowingly caused", "death recklessly caused"):
    b.append(eqp(bodily(quiet("(a)(5)(B)"), f"`{nm}`"), "(c)(4)(A)", 5))
    b.append(eqp(bodily(quiet("(a)(5)(C)"), f"`{nm}`"), "(c)(4)(G)", 1))
for nm in ("serious bodily injury attempted", "death attempted"):
    b.append(eqp(bodily(quiet("(a)(5)(B)"), f"`{nm}`"), "(c)(4)(G)", 1))
b.append(eqp(bodily(quiet("(a)(5)(C)"), "`serious bodily injury knowingly caused`"), "(c)(4)(G)", 1))
b.append(eqp(bodily(after(quiet("(a)(5)(B)")), "`death knowingly caused`"), "(c)(4)(C)", 20))
b.append("-- An attempt is conduct in violation of (a)(5)(A) only on the reading that it is.")
b.append(eqp(bodily(form(A5, "an attempt to commit it under (b)"), "`death knowingly caused`"), "(c)(4)(F)", None))
b.append(eqp(bodily(form(A5, "an attempt to commit it under (b)"), "`death knowingly caused`"), "(c)(4)(B)", 10, "`the readings with an attempt not in violation`"))
b.append(eqp(bodily(form(A5, "an attempt to commit it under (b)"), "`death attempted`"), "(c)(4)(G)", 1, "`the readings with an attempt not in violation`"))
b.append(eqp(bodily(form(harm(A5, HARM), "an attempt to commit it under (b)"), "`serious bodily injury knowingly caused`"), "(c)(4)(B)", 10, "`the readings with an attempt not in violation`"))
b.append(eqp(bodily(form(A5, "a conspiracy to commit it under (b)"), "`death knowingly caused`"), "(c)(4)(F)", None))
b.append("\n§§ `Where (c)(2)(B) and (c)(2)(C) both apply, and where (c)(4)(E) and (c)(4)(F) both apply (F1)`\n")
b.append("@@Q 5224 5224@@")
b.append("@@Q 5228 5228@@")
b.append("@@Q 5251 5252@@")
b.append("-- (B) and (C): an (a)(2) offence after a conviction that is also committed for gain. The greater governs: (C), 10. The lesser governs: (B), 5, so the")
b.append("-- aggravating fact lowers the maximum. On the third reading (B) is an exception to (A) alone, so (C) governs a repeat offence: 10, and (B) still governs a first one.")
BCV = info_rec(after(quiet('(a)(2)')), purpose('comm'))
BCF = info_rec(quiet('(a)(2)'), purpose('comm'))
RC = "`the readings with (C) governing a repeat offence`"
RLB = "`the readings with the lesser term governing for (B) and (C) only`"
RLE = "`the readings with the lesser term governing for (E) and (F) only`"
RL = "`the readings with the lesser term governing`"
b.append(eqp(BCV, "(c)(2)(C)", 10))
b.append(eqp(BCV, "(c)(2)(B)", 5, RL))
b.append(eqp(BCV, "(c)(2)(B)", 5, RLB))
b.append(eqp(BCV, "(c)(2)(C)", 10, RLE))
b.append(eqp(BCV, "(c)(2)(C)", 10, RC))
b.append(eqp(BCF, "(c)(2)(B)", 5))
b.append(eqp(BCF, "(c)(2)(B)", 5, RL))
b.append(eqp(BCF, "(c)(2)(B)", 5, RC))
b.append("-- The same pair when only (C) applies, or only (B) applies, or neither: no reading matters.")
b.append(eqp(after(quiet('(a)(2)')), "(c)(2)(C)", 10, RL))
b.append(eqp(after(quiet('(a)(2)')), "(c)(2)(C)", 10, RC))
b.append(eqp(quiet('(a)(2)'), "(c)(2)(A)", 1, RC))
b.append("-- (E) and (F): serious bodily injury and death together. The greater governs: (F), life. The lesser governs: (E), 20, so the aggravating fact lowers the maximum.")
EF = bodily(A5, "`serious bodily injury and death`")
b.append(eqp(EF, "(c)(4)(F)", None))
b.append(eqp(EF, "(c)(4)(E)", 20, RL))
b.append(eqp(EF, "(c)(4)(E)", 20, RLE))
b.append(eqp(EF, "(c)(4)(F)", None, RLB))
b.append(eqp(EF, "(c)(4)(F)", None, RC))
b.append(eqp(bodily(A5, "`death knowingly caused`"), "(c)(4)(F)", None, RLE))
b.append(eqp(bodily(A5, "`serious bodily injury knowingly caused`"), "(c)(4)(E)", 20, RLE))
write("s1030-test-c4", ["s1030-e-definitions", "s1030-harm-factors", "s1030-a-offences", "s1030-c-penalties", "s1030-g-civil-action"], "\n".join(b))

# ----------------------------------------------------------------------------------------------------------------------
# 5. (g)
# ----------------------------------------------------------------------------------------------------------------------
b = []
b.append("§ `(g): the civil action`\n")
b.append("""
-- Who may sue; the factor gate (which stops at (V)); the limit to economic damages; the 2-year limit; the exclusion for negligent design.
-- Dates are written with DATE_FROM_DMY day month year.
""")
def dt(d, m, y): return f"(DATE_FROM_DMY {d} {m} {y})"
IND = "`an individual`"
def claim(h, kind=IND, damage="`damage to the integrity of data`", loss="`no loss`", reason="TRUE", action="`not for design or manufacture`"):
    return f"(`Civil claim` OF {kind}, {damage}, {loss}, {reason}, {h}, {action})"

b.append("§§ `Who may sue: a person who suffers damage or loss by reason of a violation`\n")
b.append("@@Q 5292 5292@@")
H1 = "(`harm of loss` 5000)"
for kind in ["`an individual`", "`a firm`", "`a corporation`", "`an educational institution`", "`a financial institution`", "`the United States`", "`a governmental entity other than the United States`", "`another legal or other entity`"]:
    b.append(f"#ASSERT `the claimant is a person within (e)(12)` {kind} EQUALS TRUE")
    b.append(f"#ASSERT `the claimant is a person who suffers damage or loss by reason of a violation of this section` {claim(H1, kind=kind)} EQUALS TRUE")
b.append("-- Damage alone is enough; loss alone is enough; neither is not; and the damage or loss must be by reason of a violation.")
b.append(f"#ASSERT `the claimant is a person who suffers damage or loss by reason of a violation of this section` {claim(H1, loss='`no loss`')} EQUALS TRUE")
b.append(f"#ASSERT `the claimant is a person who suffers damage or loss by reason of a violation of this section` {claim(H1, damage='`no impairment`', loss='(`a loss of` 0.01)')} EQUALS TRUE")
b.append(f"#ASSERT `the claimant is a person who suffers damage or loss by reason of a violation of this section` {claim(H1, damage='`no impairment`', loss='(`a loss of` 0)')} EQUALS FALSE")
b.append(f"#ASSERT `the claimant is a person who suffers damage or loss by reason of a violation of this section` {claim(H1, reason='FALSE')} EQUALS FALSE")
b.append(f"#ASSERT `the conditions of (g) other than the time limit are met` {claim(H1, reason='FALSE')} {G} EQUALS FALSE")

b.append("\n§§ `The factor gate: (I) to (V) open it, (VI) alone does not, and none does not`\n")
b.append("@@Q 5292 5292@@")
gate_cases = [
 ("none", "`no harm`", False),
 ("(I)", "(`harm of loss` 5000)", True),
 ("(II)", f"(`harm of medical` {med(imp=1, diag=1)})", True),
 ("(III)", "`harm of physical injury`", True),
 ("(IV)", f"(`harm of public` {pub(h=1)})", True),
 ("(V)", f"(`harm of government` {gov(forr=1, sec=1)})", True),
 ("(VI) alone, 10 protected computers", "(`harm of protected computers` 10)", False),
 ("(VI) alone, 11 protected computers", "(`harm of protected computers` 11)", False),
]
for nm, h, gate in gate_cases:
    cl = claim(h)
    b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {cl} {G} EQUALS {'TRUE' if gate else 'FALSE'}")
    b.append(f"#ASSERT `the relief available under (g), apart from the time limit` {cl} {G} EQUALS {NOCIVIL if not gate else (ECON if nm == '(I)' else FULL)}")
b.append("-- The United States as claimant: the related-course loss of (I) counts, because the proceeding is brought by the United States.")
b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {claim('(`harm of loss and related loss` 0 5000)', kind='`the United States`')} {G} EQUALS TRUE")
b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {claim('(`harm of loss and related loss` 0 5000)')} {G} EQUALS FALSE")
b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {claim('(`harm of loss and related loss` 0 5000)', kind='`a governmental entity other than the United States`')} {G} EQUALS FALSE")
b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {claim('(`harm of loss and related loss` 4999.99 0.01)', kind='`the United States`')} {G} EQUALS TRUE")
b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {claim('(`harm of loss and related loss` 4999.99 0.01)')} {G} EQUALS FALSE")

b.append("-- The claimant is one of the persons whose loss is aggregated: (g) counts the greater of the aggregate field and the claimant's own loss, not their sum.")
def own(d): return f"(`a loss of` {d})"
for ownv, agg, ok in [("1000000", "0", True), ("5000", "0", True), ("4999.99", "0", False), ("5000.01", "0", True), ("1000", "5000", True),
                      ("5000", "4999.99", True), ("3000", "4000", False), ("0", "5000", True), ("0", "4999.99", False)]:
    h = "`no harm`" if agg == "0" else f"(`harm of loss` {agg})"
    cl = claim(h, damage=('`damage to the integrity of data`' if ownv == '0' else '`no impairment`'), loss=own(ownv))   # a claimant with no own loss needs damage, or has no standing
    b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {cl} {G} EQUALS {'TRUE' if ok else 'FALSE'}")
    b.append(f"#ASSERT `the relief available under (g), apart from the time limit` {cl} {G} EQUALS {ECON if ok else NOCIVIL}")

b.append("\n§§ `The related-course loss in a civil action by the United States (F7)`\n")
b.append("@@Q 5235 5235@@")
b.append("@@Q 5292 5292@@")
GU = "`the (g) readings with a civil action by the United States not counting the related loss`"
b.append("-- The United States sues. Whether its civil action is a \"proceeding brought by the United States\" decides whether the related-course loss counts: at TRUE it does, at FALSE never.")
for (l_, rl_), (a1, a2) in [(("0", "5000"), ("TRUE", "FALSE")), (("4999.99", "0.01"), ("TRUE", "FALSE")), (("5000", "0"), ("TRUE", "TRUE")), (("4999.99", "0"), ("FALSE", "FALSE")), (("3000", "2000"), ("TRUE", "FALSE"))]:
    cu = claim(f"(`harm of loss and related loss` {l_} {rl_})", kind="`the United States`")
    b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {cu} {G} EQUALS {a1}")
    b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {cu} {GU} EQUALS {a2}")
b.append("-- Nobody else's civil action counts it, at either value.")
ci = claim("(`harm of loss and related loss` 0 5000)")
b.append(f"#ASSERT `the conduct involves 1 of the factors for a civil action` {ci} {GU} EQUALS FALSE")
b.append("\n§§ `Damages for a violation involving only (I) are limited to economic damages`\n")
b.append("@@Q 5292 5292@@")
def hh(loss=0, med_=None, phys=False, pub_=None, gov_=None, comp=0):
    return (f"(`Harm caused` OF {loss}, 0, {med_ or '`no medical harm`'}, {'TRUE' if phys else 'FALSE'}, "
            f"{pub_ or '`no public harm`'}, {gov_ or '`no government computer harm`'}, {comp})")
R3 = {"take": G, "no (VI)": "`the (g) readings with (VI) not counted against only (I)`"}
b.append(f"#ASSERT `damages are limited to economic damages` {claim(hh(loss=5000))} {G} EQUALS TRUE")
b.append(f"#ASSERT `damages are limited to economic damages` {claim(hh(loss=5000, med_=med(mod=1, exam=1)))} {G} EQUALS FALSE")
b.append(f"#ASSERT `damages are limited to economic damages` {claim(hh(loss=5000, phys=True))} {G} EQUALS FALSE")
b.append(f"#ASSERT `damages are limited to economic damages` {claim(hh(loss=5000, pub_=pub(s=1)))} {G} EQUALS FALSE")
b.append(f"#ASSERT `damages are limited to economic damages` {claim(hh(loss=5000, gov_=gov(by=1, just=1)))} {G} EQUALS FALSE")
b.append("-- (I) with (VI): not \"only\" (I) on the reading that conduct described in (VI) is other conduct, and \"only\" (I) on the other.")
b.append(f"#ASSERT `damages are limited to economic damages` {claim(hh(loss=5000, comp=10))} `the (g) readings I take` EQUALS FALSE")
b.append(f"#ASSERT `damages are limited to economic damages` {claim(hh(loss=5000, comp=10))} `the (g) readings with (VI) not counted against only (I)` EQUALS TRUE")
b.append(f"#ASSERT `damages are limited to economic damages` {claim(hh(loss=5000, comp=9))} `the (g) readings I take` EQUALS TRUE")
b.append(f"#ASSERT `the relief available under (g), apart from the time limit` {claim(hh(loss=5000, comp=10))} `the (g) readings I take` EQUALS {FULL}")
b.append(f"#ASSERT `the relief available under (g), apart from the time limit` {claim(hh(loss=5000, comp=10))} `the (g) readings with (VI) not counted against only (I)` EQUALS {ECON}")
b.append("-- Without (I) the limit has nothing to bite on: (II) alone is full relief.")
b.append(f"#ASSERT `damages are limited to economic damages` {claim(hh(med_=med(mod=1, exam=1)))} {G} EQUALS FALSE")
b.append(f"#ASSERT `the relief available under (g), apart from the time limit` {claim(hh(med_=med(mod=1, exam=1)))} {G} EQUALS {FULL}")

b.append("\n§§ `No action for the negligent design or manufacture of hardware, software or firmware`\n")
b.append("@@Q 5292 5292@@")
def act(d=0, m=0, hw=0, sw=0, fw=0):
    v = lambda x: "TRUE" if x else "FALSE"
    return f"(`The action is for` OF {v(d)}, {v(m)}, {v(hw)}, {v(sw)}, {v(fw)})"
for dm, dmn in [(dict(d=1), "negligent design"), (dict(m=1), "negligent manufacture")]:
    for th, thn in [(dict(hw=1), "computer hardware"), (dict(sw=1), "computer software"), (dict(fw=1), "firmware")]:
        kk = dict(dm); kk.update(th)
        a = act(**kk)
        b.append(f"#ASSERT `the action is for the negligent design or manufacture of computer hardware, software or firmware` {claim(H1, action=a)} EQUALS TRUE")
        b.append(f"#ASSERT `the relief available under (g), apart from the time limit` {claim(H1, action=a)} {G} EQUALS {NOCIVIL}")
for a in [act(d=1), act(m=1), act(hw=1), act(sw=1), act(fw=1), act()]:
    b.append(f"#ASSERT `the action is for the negligent design or manufacture of computer hardware, software or firmware` {claim(H1, action=a)} EQUALS FALSE")
b.append(f"#ASSERT `the relief available under (g), apart from the time limit` {claim(H1, action=act(d=1))} {G} EQUALS {ECON}")

CLD = claim(H1)    # a claimant who suffered damage: the discovery of the damage counts for them on either reading of F6a
def inT(begun, act_, disc, r): return f"`the action is begun in time` {CLD} {r} {begun} {act_} {disc}"
def ends(act_, disc, may="TRUE"): return f"`the date on which the 2 years end` {act_} {disc} {may}"
b.append("\n§§ `The 2-year limit, from the act: the day before, the day of and the day after the second anniversary`\n")
b.append("@@Q 5292 5292@@")
ACT = dt(15, 3, 2024)
GT, GF = "`the (g) readings I take`", "`the (g) readings with the anniversary not within`"
b.append("-- The date on which the 2 years end is the same on both readings; the readings differ on whether that date itself is in time.")
b.append(f"#ASSERT {ends(ACT, 'NOTHING')} EQUALS {dt(15,3,2026)}")
for d, tt, ff in [(14, "TRUE", "TRUE"), (15, "TRUE", "FALSE"), (16, "FALSE", "FALSE")]:
    b.append(f"#ASSERT {inT(dt(d,3,2026), ACT, 'NOTHING', GT)} EQUALS {tt}")
    b.append(f"#ASSERT {inT(dt(d,3,2026), ACT, 'NOTHING', GF)} EQUALS {ff}")
b.append("-- The same with the damage discovered on the day of the act: discovery brings the limit no later than the act does.")
for d, tt, ff in [(14, "TRUE", "TRUE"), (15, "TRUE", "FALSE"), (16, "FALSE", "FALSE")]:
    b.append(f"#ASSERT {inT(dt(d,3,2026), ACT, f'(JUST {ACT})', GT)} EQUALS {tt}")
    b.append(f"#ASSERT {inT(dt(d,3,2026), ACT, f'(JUST {ACT})', GF)} EQUALS {ff}")
b.append("-- A 29 February act: daydate takes the second anniversary to 28 February 2026, so an act on 29 February gets the same date as an act on 28 February")
b.append("-- and its 2 years are a day shorter (NOTES.md, S14). Both days, at both values of F4.")
LEAP = dt(29, 2, 2024)
LEAP28 = dt(28, 2, 2024)
b.append(f"#ASSERT {ends(LEAP, 'NOTHING')} EQUALS {dt(28,2,2026)}")
b.append(f"#ASSERT {ends(LEAP28, 'NOTHING')} EQUALS {dt(28,2,2026)}")
for a_ in (LEAP, LEAP28):
    for d, m, tt, ff in [(27, 2, "TRUE", "TRUE"), (28, 2, "TRUE", "FALSE"), (1, 3, "FALSE", "FALSE")]:
        b.append(f"#ASSERT {inT(dt(d,m,2026), a_, 'NOTHING', GT)} EQUALS {tt}")
        b.append(f"#ASSERT {inT(dt(d,m,2026), a_, 'NOTHING', GF)} EQUALS {ff}")

b.append("\n§§ `The 2-year limit, from the discovery of the damage`\n")
b.append("@@Q 5292 5292@@")
DISC = dt(1, 8, 2025)
b.append(f"#ASSERT {ends(ACT, f'(JUST {DISC})')} EQUALS {dt(1,8,2027)}")
b.append("-- Either date will do, so the later of the two second anniversaries ends the 2 years; a discovery date before the act cannot make it earlier.")
b.append(f"#ASSERT {ends(ACT, f'(JUST {dt(1,1,2024)})')} EQUALS {dt(15,3,2026)}")
for d, m, y, tt, ff in [(31, 7, 2027, "TRUE", "TRUE"), (1, 8, 2027, "TRUE", "FALSE"), (2, 8, 2027, "FALSE", "FALSE")]:
    b.append(f"#ASSERT {inT(dt(d,m,y), ACT, f'(JUST {DISC})', GT)} EQUALS {tt}")
    b.append(f"#ASSERT {inT(dt(d,m,y), ACT, f'(JUST {DISC})', GF)} EQUALS {ff}")
b.append("-- Either date will do: after the second anniversary of the act, and before that of the discovery, the action is in time.")
b.append(f"#ASSERT {inT(dt(1,6,2026), ACT, f'(JUST {DISC})', GT)} EQUALS TRUE")
b.append(f"#ASSERT {inT(dt(1,6,2026), ACT, 'NOTHING', GT)} EQUALS FALSE")
b.append("-- A discovery on 29 February 2024 and an act long before: the discovery limb alone, clamped to 28 February 2026.")
b.append(f"#ASSERT {ends(dt(1,1,2020), f'(JUST {LEAP})')} EQUALS {dt(28,2,2026)}")
b.append(f"#ASSERT {inT(dt(1,3,2026), dt(1,1,2020), f'(JUST {LEAP})', GT)} EQUALS FALSE")

b.append("\n§§ `Whose damage is discovered, and may a claimant who suffered only loss count from it? (F6a)`\n")
b.append("@@Q 5292 5292@@")
b.append("-- A claimant with $10,000 of loss and no damage, an act on 1 January 2020, an action begun on 1 June 2024, damage discovered on 1 January 2023.")
b.append("-- On the reading that the discovery counts for a loss-only claimant, the 2 years end on 1 January 2025 and the action is in time; on the other, the act alone counts and it is not.")
LOSSONLY = claim("(`harm of loss` 10000)", damage="`no impairment`", loss="(`a loss of` 10000)")
GL = "`the (g) readings with no discovery for a claimant who suffered loss and no damage`"
A20 = dt(1, 1, 2020)
D23 = f"(JUST {dt(1,1,2023)})"
b.append(f"#ASSERT `the date of the discovery of the damage may be counted from` {LOSSONLY} {GT} EQUALS TRUE")
b.append(f"#ASSERT `the date of the discovery of the damage may be counted from` {LOSSONLY} {GL} EQUALS FALSE")
b.append(f"#ASSERT `the date of the discovery of the damage may be counted from` {CLD} {GT} EQUALS TRUE")
b.append(f"#ASSERT `the date of the discovery of the damage may be counted from` {CLD} {GL} EQUALS TRUE")
b.append(f"#ASSERT `the action is begun in time` {LOSSONLY} {GT} {dt(1,6,2024)} {A20} {D23} EQUALS TRUE")
b.append(f"#ASSERT `the action is begun in time` {LOSSONLY} {GL} {dt(1,6,2024)} {A20} {D23} EQUALS FALSE")
b.append(f"#ASSERT `the action is begun in time` {CLD} {GL} {dt(1,6,2024)} {A20} {D23} EQUALS TRUE")
b.append(f"#ASSERT `the relief available under (g) for an action begun on` {LOSSONLY} {GT} {dt(1,6,2024)} {A20} {D23} EQUALS {ECON}")
b.append(f"#ASSERT `the relief available under (g) for an action begun on` {LOSSONLY} {GL} {dt(1,6,2024)} {A20} {D23} EQUALS {NOCIVIL}")
b.append(f"#ASSERT `the relief available under (g) for an action begun on` {LOSSONLY} {GL} {dt(1,6,2024)} {A20} NOTHING EQUALS {NOCIVIL}")

b.append("\n§§ `All of (g): relief for an action begun on a given day`\n")
b.append("@@Q 5292 5292@@")
CL = claim(H1)
b.append(f"#ASSERT `the relief available under (g) for an action begun on` {CL} {GT} {dt(15,3,2026)} {ACT} NOTHING EQUALS {ECON}")
b.append(f"#ASSERT `the relief available under (g) for an action begun on` {CL} {GT} {dt(16,3,2026)} {ACT} NOTHING EQUALS {NOCIVIL}")
b.append(f"#ASSERT `the relief available under (g) for an action begun on` {CL} {GF} {dt(15,3,2026)} {ACT} NOTHING EQUALS {NOCIVIL}")
b.append(f"#ASSERT `the relief available under (g) for an action begun on` {claim(hh(med_=med(mod=1, exam=1)))} {GT} {dt(15,3,2026)} {ACT} NOTHING EQUALS {FULL}")
b.append(f"#ASSERT `the relief available under (g) for an action begun on` {claim('`no harm`')} {GT} {dt(15,3,2026)} {ACT} NOTHING EQUALS {NOCIVIL}")
b.append("\n§§ `(g) was added on 13 September 1994: an act done before that day is refused, not answered`\n")
b.append("-- Subsection (g) was added by Pub. L. 103-322, section 290001(d), enacted on 13 September 1994 (usc18-notes.txt). Before this change each of these")
b.append("-- asks was answered: an act in 1990, discovered in 2025, was actionable. The day before, the day of and the day after are tested.")
ADDED = "18 U.S.C. 1030(g) was added by Pub. L. 103-322, section 290001(d), enacted on 13 September 1994, so this encoding does not say whether there is an action under it for an act done before that date"
b.append(f"#ASSERT `the act was done before subsection (g) was added` {dt(12,9,1994)} EQUALS TRUE")
b.append(f"#ASSERT `the act was done before subsection (g) was added` {dt(13,9,1994)} EQUALS FALSE")
b.append(f"#ASSERT `the act was done before subsection (g) was added` {dt(14,9,1994)} EQUALS FALSE")
for d, m, y in [(1,6,1990), (12,9,1994)]:
    b.append(f'#ASSERT REFUSED `the relief available under (g) for an action begun on` {CL} {GT} {dt(1,6,2025)} {dt(d,m,y)} (JUST {dt(1,3,2025)}) BECAUSE "{ADDED}"')
for d in (13, 14):
    b.append(f"#ASSERT `the relief available under (g) for an action begun on` {CL} {GT} {dt(1,6,2025)} {dt(d,9,1994)} (JUST {dt(1,3,2025)}) EQUALS {ECON}")
b.append("-- The time limit is tested first, and then the other conditions: where either says no, the answer is no whatever the act's date,")
b.append("-- because it is no whether or not (g) reaches an act that old. The refusal is for an action that would otherwise be given.")
for d, m, y, disc in [(1,6,1990, "(JUST " + dt(2,6,1990) + ")"), (12,9,1994, "NOTHING")]:
    b.append(f"#ASSERT `the relief available under (g) for an action begun on` {CL} {GT} {dt(1,6,2025)} {dt(d,m,y)} {disc} EQUALS {NOCIVIL}")
b.append(f"#ASSERT `the relief available under (g) for an action begun on` {claim('`no harm`')} {GT} {dt(1,6,2025)} {dt(1,6,1990)} (JUST {dt(1,3,2025)}) EQUALS {NOCIVIL}")
write("s1030-test-g", ["s1030-e-definitions", "s1030-harm-factors", "s1030-g-civil-action"], "\n".join(b))

# ----------------------------------------------------------------------------------------------------------------------
# 6. (e) definitions
# ----------------------------------------------------------------------------------------------------------------------
b = []
b.append("§ `(e): the definitions that (c) and (g) rely on`\n")
b.append("§§ `(e)(8) damage`\n")
b.append("@@Q 5284 5284@@")
def imp(ti=0, ta=0, d=0, p=0, sy=0, inf=0):
    v = lambda x: "TRUE" if x else "FALSE"
    return f"(Impairment OF {v(ti)}, {v(ta)}, {v(d)}, {v(p)}, {v(sy)}, {v(inf)})"
for a in ("ti", "ta"):
    for o in ("d", "p", "sy", "inf"):
        b.append(f"#ASSERT `the impairment is damage within (e)(8)` {imp(**{a: 1, o: 1})} EQUALS TRUE")
b.append(f"#ASSERT `the impairment is damage within (e)(8)` {imp(ti=1, ta=1)} EQUALS FALSE")
for o in ("d", "p", "sy", "inf"):
    b.append(f"#ASSERT `the impairment is damage within (e)(8)` {imp(**{o: 1})} EQUALS FALSE")
b.append(f"#ASSERT `the impairment is damage within (e)(8)` `no impairment` EQUALS FALSE")
b.append("\n§§ `(e)(11) loss`\n")
b.append("@@Q 5287 5287@@")
comps = 7
for i in range(comps):
    vals = ["0"] * comps
    vals[i] = "1"
    b.append(f"#ASSERT `the loss within (e)(11), in dollars` (`Loss facts` OF {', '.join(vals)}) EQUALS 1")
b.append("#ASSERT `the loss within (e)(11), in dollars` (`Loss facts` OF 1, 2, 3, 4, 5, 6, 7) EQUALS 28")
b.append("#ASSERT `the loss within (e)(11), in dollars` `no loss` EQUALS 0")
b.append("#ASSERT `the loss within (e)(11), in dollars` (`Loss facts` OF 4999.99, 0, 0, 0, 0, 0, 0.01) EQUALS 5000")
b.append("\n§§ `(e)(10) conviction: the term in the State conviction`\n")
b.append("@@Q 5286 5286@@")
for years, exp in [("(`not more than` 0.5)", "FALSE"), ("(`not more than` 1)", "FALSE"), ("(`not more than` 1.01)", "TRUE"), ("(`not more than` 2)", "TRUE"), ("`any term of years or for life`", "TRUE")]:
    b.append(f"#ASSERT `punishable for more than 1 year` {years} EQUALS {exp}")
b.append("#ASSERT `the earlier conviction is a conviction for the purposes of (c)` `no earlier conviction` TRUE EQUALS FALSE")
b.append("#ASSERT `the earlier conviction is a conviction for the purposes of (c)` `a conviction for another offence under this section` TRUE EQUALS TRUE")
b.append("-- Whether (e)(10)'s State conviction is a conviction \"for another offense under this section\" is a reading (F9): at FALSE only the federal one counts.")
b.append("#ASSERT `the earlier conviction is a conviction for the purposes of (c)` `a conviction for another offence under this section` FALSE EQUALS TRUE")
b.append("#ASSERT `the earlier conviction is a conviction for the purposes of (c)` (`a conviction under the law of a State` OF (`not more than` 2), TRUE, FALSE) TRUE EQUALS TRUE")
b.append("#ASSERT `the earlier conviction is a conviction for the purposes of (c)` (`a conviction under the law of a State` OF (`not more than` 2), TRUE, FALSE) FALSE EQUALS FALSE")
b.append("#ASSERT `the earlier conviction is a conviction for the purposes of (c)` (`a conviction under the law of a State` OF `any term of years or for life`, FALSE, TRUE) FALSE EQUALS FALSE")
write("s1030-test-definitions", ["s1030-e-definitions"], "\n".join(b))

# ----------------------------------------------------------------------------------------------------------------------
# 7. The seats
# ----------------------------------------------------------------------------------------------------------------------
b = []
b.append("§ `The two seats`\n")
b.append("""
-- The accused: the most imprisonment, the paragraph that sets it, and the fine (which 18 U.S.C. 3571 amounts, not encoded).
-- The person who suffered damage or loss: may I sue, for what, by when.
""")
b.append("§§ `The accused`\n")
b.append("@@Q 5217 5218@@")
FINE = "`a fine under this title, whose amount 18 U.S.C. 3571 sets and this encoding does not compute`"
def allows(p, years):
    t = "`any term of years or for life`" if years is None else f"(`not more than` {years})"
    return f"`What (c) allows` OF `{p}`, {t}, {FINE}"
def ask(c, r=R): return f"`what is the most I can be imprisoned for` {c} {r}"
b.append(f"#ASSERT {ask(info(quiet('(a)(2)'), '(`information worth` 5000)'))} EQUALS {allows('(c)(2)(A)', 1)}")
b.append(f"#ASSERT {ask(info(quiet('(a)(2)'), '(`information worth` 5000.01)'))} EQUALS {allows('(c)(2)(B)', 5)}")
b.append(f"#ASSERT {ask(harm(quiet('(a)(5)(A)'), '(`harm of protected computers` 10)'))} EQUALS {allows('(c)(4)(B)', 10)}")
b.append(f"#ASSERT {ask(bodily(quiet('(a)(5)(A)'), '`death knowingly caused`'))} EQUALS {allows('(c)(4)(F)', None)}")
b.append(f"#ASSERT {ask(after(quiet('(a)(1)')))} EQUALS {allows('(c)(1)(B)', 20)}")
b.append("-- The same two overlaps as the proofs name, answered by the reading the accused is asked to give.")
OV = info_rec(after(quiet('(a)(2)')), purpose('comm'))
b.append(f"#ASSERT {ask(OV)} EQUALS {allows('(c)(2)(C)', 10)}")
b.append(f"#ASSERT {ask(OV, '`the readings with the lesser term governing`')} EQUALS {allows('(c)(2)(B)', 5)}")
b.append("-- A conspiracy, on the reading that no paragraph names one, and an (a)(4) charge inside the carve-out, are refused, with the reason.")
b.append(f"#ASSERT REFUSED {ask(form(quiet('(a)(2)'), 'a conspiracy to commit it under (b)'), '`the readings with no punishment for a conspiracy`')} BECAUSE \"no paragraph of 18 U.S.C. 1030(c) names a conspiracy, and the reading that a conspiracy is punished as its offence is not taken\"")
b.append(f"#ASSERT REFUSED {ask(use(quiet('(a)(4)'), '(`only the use of the computer, worth` 5000)'))} BECAUSE \"the object of the fraud and the thing obtained consist only of the use of the computer, and its value is not more than $5,000 in any 1-year period, so there is no offence under (a)(4)\"")
b.append(f"#ASSERT {ask(use(quiet('(a)(4)'), '(`only the use of the computer, worth` 5000.01)'))} EQUALS {allows('(c)(3)(A)', 5)}")
b.append("\n§§ `The person who suffered damage or loss`\n")
b.append("@@Q 5292 5292@@")
def vclaim(h): return claim(h)
VG = "`the (g) readings I take`"
def may(h, d, act_, disc, r=VG): return f"`may I bring a civil action under (g)` {vclaim(h)} {r} {d} {act_} {disc}"
def which(h, d, act_, disc, r=VG): return f"`which relief may I get under (g)` {vclaim(h)} {r} {d} {act_} {disc}"
b.append(f"#ASSERT {may(H1, dt(15,3,2026), ACT, 'NOTHING')} EQUALS TRUE")
b.append(f"#ASSERT {may(H1, dt(16,3,2026), ACT, 'NOTHING')} EQUALS FALSE")
b.append(f"#ASSERT {may('(`harm of protected computers` 10)', dt(15,3,2026), ACT, 'NOTHING')} EQUALS FALSE")
b.append("-- A claimant who has stated only their own costs, $5,000, and left the aggregate loss at 0: the greater of the two is counted.")
b.append(f"#ASSERT `may I bring a civil action under (g)` {claim('`no harm`', damage='`no impairment`', loss='(`a loss of` 5000)')} {VG} {dt(15,3,2026)} {ACT} NOTHING EQUALS TRUE")
b.append(f"#ASSERT `may I bring a civil action under (g)` {claim('`no harm`', damage='`no impairment`', loss='(`a loss of` 4999.99)')} {VG} {dt(15,3,2026)} {ACT} NOTHING EQUALS FALSE")
b.append(f"#ASSERT {which(H1, dt(15,3,2026), ACT, 'NOTHING')} EQUALS {ECON}")
b.append(f"#ASSERT {which('`harm of physical injury`', dt(15,3,2026), ACT, 'NOTHING')} EQUALS {FULL}")
b.append(f"#ASSERT {which('`harm of physical injury`', dt(16,3,2026), ACT, 'NOTHING')} EQUALS {NOCIVIL}")
b.append(f"#ASSERT `by when must I begin my action under (g)` {VG} {ACT} NOTHING {CLD} EQUALS (`By when` OF {dt(15,3,2026)}, TRUE)")
b.append(f"#ASSERT `by when must I begin my action under (g)` {VG} {ACT} (JUST {DISC}) {CLD} EQUALS (`By when` OF {dt(1,8,2027)}, TRUE)")
b.append(f"#ASSERT `by when must I begin my action under (g)` {VG} {ACT} (JUST {DISC}) {LOSSONLY} EQUALS (`By when` OF {dt(1,8,2027)}, TRUE)")
b.append(f"#ASSERT `by when must I begin my action under (g)` {GL} {ACT} (JUST {DISC}) {LOSSONLY} EQUALS (`By when` OF {dt(15,3,2026)}, TRUE)")
b.append(f"#ASSERT `by when must I begin my action under (g)` {GL} {ACT} (JUST {DISC}) {CLD} EQUALS (`By when` OF {dt(1,8,2027)}, TRUE)")
b.append(f"#ASSERT `by when must I begin my action under (g)` `the (g) readings with the anniversary not within` {ACT} NOTHING {CLD} EQUALS (`By when` OF {dt(15,3,2026)}, FALSE)")
b.append("-- (g) was added on 13 September 1994: the three claimant's questions refuse an act done before that day.")
ADDED_S = ADDED
ACT90 = dt(1,6,1990)
for act_ in (ACT90, dt(12,9,1994)):
    b.append(f'#ASSERT REFUSED {may(H1, dt(1,6,2025), act_, "(JUST " + dt(1,3,2025) + ")")} BECAUSE "{ADDED_S}"')
    b.append(f'#ASSERT REFUSED {which(H1, dt(1,6,2025), act_, "(JUST " + dt(1,3,2025) + ")")} BECAUSE "{ADDED_S}"')
    b.append(f'#ASSERT REFUSED `by when must I begin my action under (g)` {VG} {act_} NOTHING {CLD} BECAUSE "{ADDED_S}"')
b.append(f'#ASSERT {may(H1, dt(1,6,2025), dt(13,9,1994), "(JUST " + dt(1,3,2025) + ")")} EQUALS TRUE')
b.append(f'#ASSERT {which(H1, dt(1,6,2025), dt(13,9,1994), "(JUST " + dt(1,3,2025) + ")")} EQUALS {ECON}')
b.append(f"#ASSERT `by when must I begin my action under (g)` {VG} {dt(13,9,1994)} NOTHING {CLD} EQUALS (`By when` OF {dt(13,9,1996)}, TRUE)")
b.append("-- An action out of time, or failing another condition of (g), is answered FALSE whatever the act's date.")
b.append(f'#ASSERT {may(H1, dt(1,6,2025), ACT90, "(JUST " + dt(2,6,1990) + ")")} EQUALS FALSE')
b.append(f'#ASSERT {which(H1, dt(1,6,2025), ACT90, "(JUST " + dt(2,6,1990) + ")")} EQUALS {NOCIVIL}')
b.append(f'#ASSERT {may(H1, dt(1,6,2025), dt(12,9,1994), "NOTHING")} EQUALS FALSE')
b.append(f'#ASSERT {may("`no harm`", dt(1,6,2025), ACT90, "(JUST " + dt(1,3,2025) + ")")} EQUALS FALSE')
write("s1030-test-seat", ["s1030-e-definitions", "s1030-harm-factors", "s1030-a-offences", "s1030-c-penalties", "s1030-g-civil-action", "s1030-seat", "s1030-seat-victim"], "\n".join(b))
print("ok")
