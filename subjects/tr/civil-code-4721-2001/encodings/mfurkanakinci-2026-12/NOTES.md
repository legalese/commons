# NOTES — Turkish Civil Code (Law No. 4721 / TMK) — Inheritance & Reserved Shares

## Scope

This encoding covers statutory intestate succession shares, reserved portions (*saklı pay*), disposable portion (*tasarruf nisabı*), and reduction action eligibility (*tenkis*) under **Law No. 4721** (*Türk Medeni Kanunu*, Official Gazette No. 24607 of 2001-12-08) from `../../registers/source-bundle/tr-4721-tr.txt`: Articles 495–497, 499, 505–507(1), and 560(1).

Out of scope: net estate deduction accounting (Art. 507(2)), out-of-wedlock filiation establishment (Art. 498, inert in bundle), escheat to the State (Art. 501), disinheritance (Art. 510), and reduction priority among multiple gifts/wills (Art. 570).

## Seat

Primary seat: `tr-4721-seat.l4` (heir, surviving spouse, or descendant).

## Historical source texts

Companion historical provisions deposited in `../../registers/source-bundle/tr-4721-historical-tr.txt` (original Law No. 4721 Arts. 505–506 with 1/8 sibling reserved share and Law No. 5650 Arts. 1–3 effective `2007-05-10`).

## Checks

- Official compiler: `l4 1.7.119 (main, 48f25ea, 2026-12-20)` via `check.sh` — **4 modules; 0 errors; 21 assertions satisfied, 0 failed, 0 refused; identical on main; check.sh exit 0**.
- Source references: `srcrefs.py check --strict ../../registers/source-bundle/tr-4721-tr.txt *.l4: 25 src: lines, 3 runs, 3 locators, 0 problems`.

## Before trusting this encoding

- **Representation and sub-line splits:** Pre-2007 sibling reserved shares (`1/8`) belonged solely to surviving siblings and never passed by representation to nieces/nephews (explicitly separated in `Parentela configuration`). Asymmetric maternal/paternal half-sibling splits and cousin-only sub-lines require case-level genealogical decomposition.
- **Before trusting this encoding:** Independent Turkish inheritance-law review (HG1), full per-stirpes representation trees, marital property liquidation (Arts. 202–241), and State escheat (Art. 501) are out of scope.
