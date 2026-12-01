#!/usr/bin/python3 -I
"""make-pairs.py ENC OUT SUBJ : DETERMINISTIC record of the five edits.  Reads the row's pha-s12-2.l4 and pha-s12-2-tests.l4 in ENC
(read only) and writes OUT/tN/before and OUT/tN/after (module, tests, ladder/decisions.json) for N = 1..5.
The edits are the string replacements below; the test lines added for the two answer-changing pairs have their quotations sliced from the Act (SUBJ)."""
import json, os, re, shutil, sys
ENC, OUT, SUBJ = sys.argv[1], sys.argv[2], sys.argv[3]
MOD, TST = 'pha-s12-2.l4', 'pha-s12-2-tests.l4'
base_mod = open(os.path.join(ENC, MOD), encoding='utf-8').read()
base_tst = open(os.path.join(ENC, TST), encoding='utf-8').read()
act = open(os.path.join(SUBJ, 'registers/source-bundle/PHA2014.txt'), encoding='utf-8').read().split('\n')
def src(a, b):  # slice lines a..b of the deposit as comment lines, as the row's tests do
    return ''.join('-- src:%d | %s\n' % (n, act[n - 1].strip()) for n in range(a, b + 1) if act[n - 1].strip())

A = "`the applicant is the victim of the alleged contravention of section 3, 4, 5, 6 or 7 (for section 3, only the person to whom the respondent intended to cause harassment, alarm, distress or humiliation)`"
J = "`it is just and equitable in the circumstances to make a protection order`"
C = "`the respondent has contravened section 3, 4, 5, 6 or 7 in respect of the victim`"
V = "`the respondent has been convicted of that offence, or any offence specified in the Schedule, in respect of the victim`"
H = "`the respondent has voluntarily caused hurt (within the meaning given by section 321 of the Penal Code 1871) to the victim`"
K = "`the respondent is likely to continue that contravention`"
N = "`the respondent is likely to commit another contravention of section 3, 4, 5, 6 or 7 in respect of the victim`"
NAME = "`May the court make a protection order against the respondent under section 12(2)?`"
INPUTS = [A, J, C, V, H, K, N]
for x in INPUTS: assert x in base_mod and x in base_tst, x
ORIG_FORMULA = """    AND (    %s
         OR  %s
         OR  %s)
    AND (    %s
         OR  %s)
""" % (C, V, H, K, N)
assert ORIG_FORMULA in base_mod
ORIG_DESC = "@desc The court may make a protection order against the respondent under section 12(2) where the victim applies, it is just and equitable, the contravention is found or deemed, and the respondent is likely to continue it or to commit another."
assert ORIG_DESC in base_mod

def put_comment(mod, lines):  # tweak comment lines go just before the first quotation line
    i = mod.index('-- src:')
    return mod[:i] + ''.join('-- tweak: %s\n' % l for l in lines) + '\n' + mod[i:]
def rep(text, old, new, count=1):
    assert text.count(old) == count, (old, text.count(old))
    return text.replace(old, new)

def assertion(vals, expect, comment, quotes):
    """one #ASSERT in the row's own style; vals maps leaf -> bool"""
    w = ',\n'.join('               %s IS %s' % (k, 'TRUE' if v else 'FALSE') for k, v in vals.items())
    call = "%s\n          WITH %s" % (NAME, w.lstrip())
    body = ('#ASSERT %s\n' % call) if expect else ('#ASSERT NOT (%s)\n' % call)
    return comment + quotes + body + '\n'
def all_met(**over):
    d = {A: True, J: True, C: True, V: False, H: False, K: True, N: False}
    d.update(over); return d

pairs = {}
# ---------------------------------------------------------------- t1: rename a leaf (wording only)
H1 = "`the court is satisfied on the balance of probabilities that the respondent has voluntarily caused hurt (within the meaning given by section 321 of the Penal Code 1871) to the victim`"
m = put_comment(base_mod, ["t1 (after): the leaf for section 12(2A)(b) takes the Act's own opening words, 'the court is satisfied on the balance of probabilities that' (deposit lines 1409-1412); only the label changes (decided by Claude 2026-12-01, pending Meng's review)."])
m = m.replace(H, H1); t = base_tst.replace(H, H1)
pairs['t1'] = dict(mod=m, tst=t)
# ---------------------------------------------------------------- t2: reading B of F-PHA-12 (answer changes)
F2_AFTER = """    AND (    (    %s
              AND (    %s
                   OR  %s))
         OR  %s)
""" % (K, C, V, N)
m = rep(base_mod, ORIG_FORMULA, ORIG_FORMULA.split('    AND (    %s\n         OR  %s)\n' % (K, N))[0] + F2_AFTER)
m = rep(m, ORIG_DESC, "@desc The court may make a protection order against the respondent under section 12(2) where the victim applies, it is just and equitable, the contravention is found or deemed, and the respondent is likely to commit another contravention or, where a contravention was found or the respondent was convicted, to continue it.")
m = put_comment(m, ["t2 (after): reading B of fork F-PHA-12. 'That contravention' in section 12(2)(b) has a referent only where a contravention was found or the respondent was convicted;",
                    "where the first limb rests on hurt alone (section 12(2A)(b)), only the likelihood of another contravention can be met. The decision answers differently in that one case (decided by Claude 2026-12-01, pending Meng's review)."])
cm = "-- t2 (after): reading B of fork F-PHA-12. The respondent has contravened nothing and has no conviction; the first limb rests on hurt alone (section 12(2A)(b)); the court accepts only that the respondent is likely to continue 'that contravention'.\n-- Under reading B 'that contravention' has no referent there, so the second limb is not met and the answer is FALSE. Under reading A (the before file) the same facts answer TRUE. This is the assertion that tells the two readings apart (decided by Claude 2026-12-01, pending Meng's review).\n"
q = src(1395, 1397) + src(1401, 1403) + src(1409, 1412)
newt = assertion(all_met(**{C: False, H: True}), False, cm, q)
cm2 = "-- t2 (after): control. A contravention is found and the respondent has also caused hurt; 'that contravention' has a referent, so the likelihood of continuing it is enough, under both readings.\n"
newt += assertion(all_met(**{H: True}), True, cm2, src(1395, 1397))
cm3 = "-- t2 (after): control. A conviction deems the first limb met (section 12(2A)(a)); the convicted offence is the referent of 'that contravention', so the likelihood of continuing it is enough, under both readings (decided by Claude 2026-12-01, pending Meng's review).\n"
newt += assertion(all_met(**{C: False, V: True}), True, cm3, src(1395, 1397) + src(1405, 1406))
OPEN = "is open (NOTES.md, fork F-PHA-12), so the row does not use the first likelihood input."
assert base_tst.count(OPEN) == 1
t = base_tst.replace(OPEN, OPEN + " In this file (t2) reading B is taken, and the three assertions at the end use the first likelihood input (decided by Claude 2026-12-01, pending Meng's review).")
t = t.rstrip('\n') + '\n\n' + newt.rstrip('\n') + '\n'
pairs['t2'] = dict(mod=m, tst=t)
# ---------------------------------------------------------------- t3: reading B of F-PHA-02 (a NOT; answer changes)
D = "`the respondent proves a defence provided by section 3(3), 4(3), 5(3), 6(4) or 7(7)`"
F3_AFTER = """    AND (    (    %s
              AND NOT %s)
         OR  %s
         OR  %s)
""" % (C, D, V, H)
m = rep(base_mod, ORIG_FORMULA, ORIG_FORMULA.split('    AND (    %s\n' % C)[0] + F3_AFTER + '    AND (    %s\n         OR  %s)\n' % (K, N))
m = rep(m, "      %s IS A BOOLEAN\nGIVETH" % N.replace('`', '`'), "      %s IS A BOOLEAN\n      %s IS A BOOLEAN\nGIVETH" % (N, D))
m = rep(m, ORIG_DESC, "@desc The court may make a protection order against the respondent under section 12(2) where the victim applies, it is just and equitable, the contravention is found and the respondent has not proved a defence provided by the Act, or is deemed, and the respondent is likely to continue it or to commit another.")
RA = [l for l in m.split('\n') if l.startswith('-- Reading A is taken: the supplied fact means the conduct the section prohibits')]
assert len(RA) == 1
m = m.replace(RA[0], "-- Reading B is taken in this file (t3; the row takes reading A): the supplied fact means conduct for which there is no defence, so a defence the respondent proves answers a found contravention under section 12(2)(a); the new input is that defence, and it does not reach the conviction or hurt limbs of section 12(2A) (NOTES.md, fork F-PHA-02; decided by Claude 2026-12-01, pending Meng's review).")
m = put_comment(m, ["t3 (after): reading B of fork F-PHA-02. 'Has contravened' in section 12(2)(a) means conduct for which there is no defence, so a defence that the respondent proves (the Part 2 defences: sections 3(3), 4(3), 5(3), 6(4), 7(7)) answers the found contravention.",
                    "A conviction (section 12(2A)(a)) and hurt (section 12(2A)(b)) deem the first limb met and are not affected (decided by Claude 2026-12-01, pending Meng's review)."])
# every existing assertion supplies the new input FALSE (script), then new assertions
t = rep(base_tst, "               %s IS TRUE,\n" % C, "               %s IS TRUE,\n               %s IS FALSE,\n" % (C, D), count=base_tst.count("               %s IS TRUE,\n" % C))
t2_ = t.count("               %s IS FALSE,\n" % C)
t = t.replace("               %s IS FALSE,\n" % C, "               %s IS FALSE,\n               %s IS FALSE,\n" % (C, D))
t = rep(t, "-- Each leaf is flipped alone from the case in which every condition is met.\n", "-- Each leaf is flipped alone from the case in which every condition is met.\n-- t3 (after): every assertion of the before file now also supplies the new input, %s, as FALSE (added by script); the new assertions are at the end.\n" % D)
def all_met3(**over):
    d = {A: True, J: True, C: True, D: False, V: False, H: False, K: True, N: False}
    d.update(over); return d
def assertion3(vals, expect, comment, quotes):
    w = ',\n'.join('               %s IS %s' % (k, 'TRUE' if v else 'FALSE') for k, v in vals.items())
    call = "%s\n          WITH %s" % (NAME, w.lstrip())
    return comment + quotes + (('#ASSERT %s\n' % call) if expect else ('#ASSERT NOT (%s)\n' % call)) + '\n'
c1 = "-- t3 (after): reading B of fork F-PHA-02. The contravention is found, the respondent proves the defence that the conduct was reasonable (section 3(3)), and there is no conviction and no finding of hurt.\n-- Under reading B 'has contravened' means conduct for which there is no defence, so the first limb is not met and the answer is FALSE. Under reading A (the before file) the defence is not part of the input and the answer is TRUE (decided by Claude 2026-12-01, pending Meng's review).\n"
nt = assertion3(all_met3(**{D: True}), False, c1, src(451, 454) + src(1392, 1393))
c2 = "-- t3 (after): control. The respondent proves a defence but has been convicted of the offence (section 12(2A)(a)); the conviction deems the first limb met, so the defence does not change the answer.\n"
nt += assertion3(all_met3(**{D: True, C: False, V: True}), True, c2, src(1401, 1406))
c3 = "-- t3 (after): control. The respondent proves a defence but the court is satisfied that the respondent has voluntarily caused hurt to the victim (section 12(2A)(b)); that deems the first limb met, so the defence does not change the answer.\n"
nt += assertion3(all_met3(**{D: True, C: False, H: True}), True, c3, src(1401, 1403) + src(1409, 1412))
t = t.rstrip('\n') + '\n\n' + nt.rstrip('\n') + '\n'
pairs['t3'] = dict(mod=m, tst=t)
# ---------------------------------------------------------------- t4: a group of the same connective (shape only, as the Act's (2A) limbs group)
F4_AFTER = """    AND (    %s
         OR  (    %s
              OR  %s))
    AND (    %s
         OR  %s)
""" % (C, V, H, K, N)
m = rep(base_mod, ORIG_FORMULA, ORIG_FORMULA.split('    AND (    %s\n' % C)[0] + F4_AFTER)
m = put_comment(m, ["t4 (after): the two deeming limbs of section 12(2A), conviction (a) and hurt (b), sit in their own OR group inside the OR of section 12(2)(a), as subsection (2A) groups them. The answers are unchanged for every input, and so is the picture (the drawing joins a group inside a group of the same connective)."])
pairs['t4'] = dict(mod=m, tst=base_tst)
# ---------------------------------------------------------------- t5: split into a helper and a decision that calls it
HNAME = "`Is the court satisfied on the balance of probabilities that the respondent has contravened section 3, 4, 5, 6 or 7 in respect of the victim?`"
helper = """@ref s 12(2)(a) and (2A) (src:1392-1412)
@desc The court is satisfied that the respondent has contravened section 3, 4, 5, 6 or 7 in respect of the victim where the contravention is found, or is deemed under section 12(2A) by a conviction or by the court's finding that the respondent voluntarily caused hurt to the victim.
GIVEN %s IS A BOOLEAN
      %s IS A BOOLEAN
      %s IS A BOOLEAN
GIVETH A BOOLEAN
DECIDE %s IF
        %s
    OR  %s
    OR  %s

""" % (C, V, H, HNAME, C, V, H)
CALL = "%s OF %s, %s, %s" % (HNAME, C, V, H)
F5_AFTER = """    AND (%s)
    AND (    %s
         OR  %s)
""" % (CALL, K, N)
body_i = base_mod.index('@ref s 12(1)')
m = base_mod[:body_i] + helper + base_mod[body_i:]
m = rep(m, ORIG_FORMULA, ORIG_FORMULA.split('    AND (    %s\n' % C)[0] + F5_AFTER)
m = put_comment(m, ["t5 (after): the found-or-deemed contravention of section 12(2)(a) and (2A) is its own decision, and the decision on the power calls it. The call is drawn as one box; the helper is drawn as its own picture. The answer to the original question is unchanged for every input."])
pairs['t5'] = dict(mod=m, tst=base_tst, helper=True)

# ---------------------------------------------------------------- t6: the two groups written the other way round (shape only; the drawing changes)
F6_AFTER = """    AND (    %s
         OR  %s)
    AND (    %s
         OR  %s
         OR  %s)
""" % (K, N, C, V, H)
m = rep(base_mod, ORIG_FORMULA, ORIG_FORMULA.split('    AND (    %s\n' % C)[0] + F6_AFTER)
m = put_comment(m, ["t6 (after): the group of the two likelihoods, section 12(2)(b), is written before the group of the three ways the first limb is met, section 12(2)(a) with (2A).",
                    "The Act prints paragraph (a) before paragraph (b); the swap only shows that the order of groups can be edited (decided by Claude 2026-12-01, pending Meng's review). The answers are unchanged for every input."])
pairs['t6'] = dict(mod=m, tst=base_tst)

# ---------------------------------------------------------------- write
KIND = {'t1': 'rename', 't2': 'answer', 't3': 'answer', 't4': 'shape', 't5': 'split'}
PROV = 'Section 12(1), (2), (2A) and (9)'
BEFORE_CAPTION = "A court may make a protection order against the respondent if the victim applies, an order is just and equitable, and the court is satisfied that the respondent broke one of sections 3 to 7 against the victim. A conviction for that offence or a Schedule offence, or a finding that the respondent voluntarily caused hurt to the victim, counts as that finding. The court must also find that the respondent is likely to continue the breach or commit another. The picture counts the victim's application as a condition."
EDIT = {
 't1': "Edit t1 (changes only the picture's wording): the box for the hurt limb now carries the Act's own opening words, 'the court is satisfied on the balance of probabilities that'. Every answer is unchanged.",
 't2': "Edit t2 (changes what the decision answers): the likelihood of continuing 'that contravention' now counts only where a contravention was found or the respondent was convicted. Where the first limb rests on hurt alone, only the likelihood of another contravention counts. This is the second reading of fork F-PHA-12.",
 't3': "Edit t3 (changes what the decision answers): a new condition, that the respondent proves a defence provided by the Act, now defeats a found contravention. A conviction or a finding of hurt still meets the first limb. This is the second reading of fork F-PHA-02.",
 't4': "Edit t4 (the picture does not change): the conviction and hurt limbs of section 12(2A) are written as a group of their own inside the group of section 12(2)(a). The drawing joins a group inside a group of the same connective, so the picture is the same as before.",
 't6': "Edit t6 (changes only the picture's shape): the group of the two likelihoods now comes before the group of the three ways the first limb is met, the other way round from paragraphs (a) and (b) of section 12(2). Every answer is unchanged. The order is changed only to show that the order of groups can be edited.",
 't5': "Edit t5 (changes only the picture's shape): the found-or-deemed contravention is a decision of its own, and the decision on the power calls it, so the call is drawn as one box. The helper is drawn as its own picture. The first decision answers what the original answered.",
}
INTRO = "This page draws one decision of the Protection from Harassment Act 2014, whether a court may make a protection order against the respondent (section 12(2)), as it reads in one version of the L4 file. It is one half of a before-and-after pair that shows what a small edit to the L4 does to the picture. Draft; no lawyer has read it."
for tn, p in pairs.items():
    for side in ('before', 'after'):
        d = os.path.join(OUT, tn, side)
        os.makedirs(os.path.join(d, 'ladder'), exist_ok=True)
        mod = base_mod if side == 'before' else p['mod']
        tst = base_tst if side == 'before' else p['tst']
        open(os.path.join(d, MOD), 'w', encoding='utf-8').write(mod)
        open(os.path.join(d, TST), 'w', encoding='utf-8').write(tst)
        decs = [dict(id='s12-2', name=NAME.strip('`'), file=MOD, provision=PROV,
                     caption=BEFORE_CAPTION if side == 'before' else BEFORE_CAPTION + ' ' + EDIT[tn],
                     quote_lines=[[1380, 1382], [1386, 1397], [1401, 1412], [1575, 1579]])]
        if side == 'after' and p.get('helper'):
            decs.insert(0, dict(id='s12-2-found', name=HNAME.strip('`'), file=MOD, provision='Section 12(2)(a) and (2A)',
                     caption="The court is satisfied that the respondent has contravened section 3, 4, 5, 6 or 7 in respect of the victim where a contravention is found, where the respondent has been convicted of that offence or a Schedule offence, or where the court is satisfied that the respondent voluntarily caused hurt to the victim. The decision on the power to make a protection order calls this one.",
                     quote_lines=[[1392, 1393], [1401, 1412]]))
        dj = dict(id='poha-s12-2-%s-%s' % (tn, side), title='Protection from Harassment Act 2014, section 12(2): edit %s, %s' % (tn, side),
                  act={'name': 'the Protection from Harassment Act 2014', 'jurisdiction': 'Singapore'}, intro=INTRO,
                  source_text='PHA2014.txt', encoding_files=[MOD], expandCalls=False, decisions=decs)
        json.dump(dj, open(os.path.join(d, 'ladder', 'decisions.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        open(os.path.join(d, 'ladder', 'decisions.json'), 'a').write('\n')
        for f in ('build.sh', 'make-recipe.py'):
            shutil.copy2(os.path.join(ENC, 'ladder', f), os.path.join(d, 'ladder', f))
print('wrote', sorted(pairs))
