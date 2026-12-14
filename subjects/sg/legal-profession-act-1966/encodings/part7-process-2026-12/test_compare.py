"""test_compare.py: checks that compare.py's outcome rule accepts the one display difference and nothing wider.

Run from this folder:  python3 -I test_compare.py
"""
import importlib.util, os, sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('compare', os.path.join(here, 'compare.py'))
compare = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compare)

def r(*clauses):
    return ' AND '.join(f'PARTY {p} {m} {s} HENCE FULFILLED' for p, m, s in clauses)

AG, SOL, COUNCIL = '`the Attorney-General`', '`the solicitor`', '`the Council`'
S97, S95 = '`apply under section 97`', '`apply under section 95`'
cases = [
    ('identical named clauses', r((AG, 'MAY', S97), (SOL, 'MAY', S97)), r((AG, 'MAY', S97), (SOL, 'MAY', S97)), (True, 0)),
    ('clauses in another order', r((AG, 'MAY', S97), (SOL, 'MAY', S97)), r((SOL, 'MAY', S97), (AG, 'MAY', S97)), (True, 0)),
    ('bare variable for named parties', r((AG, 'MAY', S97), (SOL, 'MAY', S97), (COUNCIL, 'MAY', S97)),
        r(('applicant', 'MAY', S97), ('applicant', 'MAY', S97), ('applicant', 'MAY', S97)), (True, 3)),
    ('some exact, some bare', r((AG, 'MAY', S97), (SOL, 'MAY', S97)), r((AG, 'MAY', S97), ('applicant', 'MAY', S97)), (True, 1)),
    ('bare variable, wrong modal', r((AG, 'MAY', S97)), r(('applicant', 'MUST', S97)), (False, 0)),
    ('bare variable, wrong step', r((AG, 'MAY', S97)), r(('applicant', 'MAY', S95)), (False, 0)),
    ('bare variable, too few clauses', r((AG, 'MAY', S97), (SOL, 'MAY', S97)), r(('applicant', 'MAY', S97)), (False, 0)),
    ('bare variable, too many clauses', r((AG, 'MAY', S97)), r(('applicant', 'MAY', S97), ('applicant', 'MAY', S97)), (False, 0)),
    ('named party on the main side that differs', r((AG, 'MAY', S97)), r((SOL, 'MAY', S97)), (False, 0)),
    ('a bare variable on the unstable side is no wildcard', r(('applicant', 'MAY', S97)), r((SOL, 'MAY', S97)), (False, 0)),
    ('FULFILLED against an open clause', 'FULFILLED', r(('applicant', 'MAY', S97)), (False, 0)),
    ('an open clause against FULFILLED', r((AG, 'MAY', S97)), 'FULFILLED', (False, 0)),
    ('BREACH against none', r((AG, 'MAY', S97)) + ' BREACH', r((AG, 'MAY', S97)), (False, 0)),
    ('both FULFILLED', 'FULFILLED', 'FULFILLED', (True, 0)),
]
failed = 0
for name, u, m, want in cases:
    got = compare.outcome_same(u, m)
    if got != want:
        failed += 1
        print(f'FAIL {name}: got {got}, wanted {want}')
print(f'{len(cases) - failed} of {len(cases)} cases as expected')
sys.exit(1 if failed else 0)
