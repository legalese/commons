# Independent expected answers: New York General Business Law Article 44-B (S.8828, chapter 96 of 2026)

Written 2027-01-02 from the text file `ny-s8828-2026-ch-96.txt` alone, before seeing any encoding.
One of the companies covered by this Act is connected with the author of these answers, so every open point is decided on the words, and each reading that would help a developer is marked FAVOURS DEVELOPER.

## Conventions

- "L172" means line 172 of the text file, not the bill's own line number.
- To get the bill's line, subtract 48 on page 2, 102 on page 3, 158 on page 4, 215 on page 5, 272 on page 6, 329 on page 7, 386 on page 8 and 443 on page 9.
- "Large" means a large frontier developer; "small" means a frontier developer that is not large.
- Unless a scenario says otherwise, the model is a frontier model developed or deployed partly in New York, no exception in § 1426 applies, and the date is on or after 1 January 2027.
- Periods are counted by leaving out the day of the event, which is an assumption: the Act gives no counting rule, and no rule from other New York law was consulted.
- "Reached by § 1427(1)" means the attorney general may sue for the penalty; the penalty is never automatic ("may bring", L393).
- OPEN marks a scenario with two arguable readings or a silent text; the answer given is the one leaned to.

## A. Who is covered

### A1. Compute exactly at the threshold
- Facts: a foundation model was trained with exactly 10^26 operations, and its developer never intended more.
- Answer: no, it is not a frontier model and this does not make its developer a frontier developer.
- Provision: § 1420(9)(a) "greater than" (L148-150); § 1420(8) (L143-147).

### A2. Compute just over the threshold
- Facts: as A1, but with 10^26 + 1 operations.
- Answer: yes, it is a frontier model and its developer is a frontier developer.
- Provision: § 1420(9)(a) (L148-150); § 1420(8) (L143-147).

### A3. Fine-tuning carries the total over
- Facts: the original run used 9 x 10^25 operations and the developer's later reinforcement learning used 2 x 10^25.
- Answer: yes, the total of 1.1 x 10^26 counts and the model is a frontier model.
- Provision: § 1420(9)(b) (L151-154).

### A4. Training started, not finished
- Facts: a developer has begun a run that has used 10^25 operations so far and intends to use 3 x 10^26.
- Answer: yes, it is already a frontier developer.
- Provision: § 1420(8) "initiated the training of" and "intends to use" (L143-147).

### A5. Revenue exactly at the threshold
- Facts: a frontier developer and its affiliates together had annual gross revenues of exactly $500,000,000 in the preceding calendar year.
- Answer: no, it is not large.
- Provision: § 1420(10) "in excess of" (L155-157).

### A6. Revenue just over the threshold
- Facts: as A5, but $500,000,001.
- Answer: yes, it is large.
- Provision: § 1420(10) (L155-157).

### A7. Affiliate revenue counts
- Facts: the developer had $100 million and the parent that controls it had $450 million in the preceding calendar year.
- Answer: yes, it is large, because $550 million is counted together.
- Provision: § 1420(10) (L155-157); § 1420(1) (L89-91).

### A8. Last day before the revenue year turns over
- Facts: combined revenues were $400 million in 2026 and $600 million in 2027, and the date is 31 December 2027.
- Answer: no, it is not large, because the preceding calendar year is 2026.
- Provision: § 1420(10) (L155-157).

### A9. First day after the revenue year turns over
- Facts: as A8, but the date is 1 January 2028.
- Answer: yes, it is large from that day, and the text gives no period of grace.
- Provision: § 1420(10) (L155-157).

### A10. Model with no New York connection
- Facts: a large developer's only frontier model is developed, deployed and operated wholly outside New York.
- Answer: no, the article does not apply to that model.
- Provision: § 1425 (L382-384).

### A11. Day before commencement
- Facts: a large developer deploys a new frontier model on 31 December 2026 with no transparency report.
- Answer: no breach, because the article was not yet in force.
- Provision: bill § 3 (L470-475) and § 5 (L483-488).

### A12. Day of commencement
- Facts: as A11, but the deployment is on 1 January 2027.
- Answer: yes, it is a breach.
- Provision: bill § 3 (L470-475) and § 5 (L483-488); § 1421(3)(a) (L208-211).

## B. Frontier AI framework: § 1421(1) and (2)

### B1. Large developer with no framework
- Facts: a large developer has not written or published a framework.
- Answer: yes, it is in breach.
- Provision: § 1421(1) (L172-176).

### B2. Small developer with no framework
- Facts: a small developer has not written or published a framework.
- Answer: no breach, because the duty is on a large frontier developer only.
- Provision: § 1421(1) (L172-176).

### B3. All ten matters described
- Facts: a large developer's published framework describes in detail how it handles each of matters (a) to (j), and it applies to its frontier models.
- Answer: yes, the contents are sufficient.
- Provision: § 1421(1)(a)-(j) (L172-201).

### B4. Nine of ten matters described
- Facts: as B3, but nothing is said about securing unreleased model weights.
- Answer: no, the contents are not sufficient, because "all of the following" is required.
- Provision: § 1421(1) (L176) and (g) (L194-195).

### B5. Framework says no third parties are used (OPEN)
- Facts: a large developer's framework says, under matter (e), that it does not use third parties to assess catastrophic risk.
- Answer: the text does not clearly say; lean no, this is not sufficient.
- Reading 1: the framework must describe how the developer handles "using third parties", which presupposes some use.
- Reading 2, FAVOURS DEVELOPER: only a description is required, so an honest statement of no use describes how the matter is handled.
- Why: matter (e) is phrased as an activity like the other nine, and reading 2 would let a framework meet every matter by disclaiming it.
- Provision: § 1421(1) (L175-176) and (e) (L188-189).

### B6. Framework written but kept internal
- Facts: a large developer wrote and follows a complete framework but gives it only to customers who ask.
- Answer: yes, it is in breach, because the framework must be clearly and conspicuously published on its internet website.
- Provision: § 1421(1) (L172-174).

### B7. Framework published but not followed
- Facts: a large developer published a complete framework and then skipped a mitigation that the framework requires.
- Answer: yes, it is in breach, because it must implement and comply with the framework.
- Provision: § 1421(1) (L172-174).

### B8. Annual review, last day in time (OPEN on the meaning of "per year")
- Facts: a large developer last reviewed its framework on 1 March 2027 and reviews it again on 1 March 2028.
- Answer: yes, it is in time.
- Provision: § 1421(2)(a) (L202-203).

### B9. Annual review, one day past the anniversary (OPEN)
- Facts: as B8, but the next review is on 2 March 2028.
- Answer: the text does not clearly say; lean no, it is late.
- Reading 1: "at least once per year" means no more than one year between reviews.
- Reading 2, FAVOURS DEVELOPER: it means once in each calendar year, so any day to 31 December 2028 is in time.
- Why: reading 2 would allow nearly two years between reviews, although its wording is arguable.
- Provision: § 1421(2)(a) (L202-203).

### B10. Review finds nothing to change
- Facts: a large developer reviews its framework within the year, reasonably finds no change appropriate, and makes none.
- Answer: no breach, because an update is required only "as appropriate".
- Provision: § 1421(2)(a) (L202-203).

### B11. Material modification published on day 30
- Facts: a large developer materially modifies its framework on 1 March 2027 and publishes the modified framework and a justification on 31 March 2027.
- Answer: yes, it is in time.
- Provision: § 1421(2)(b) (L204-207).

### B12. Material modification published on day 31
- Facts: as B11, but published on 1 April 2027.
- Answer: no, it is late.
- Provision: § 1421(2)(b) (L204-207).

### B13. Modified framework published without a justification
- Facts: as B11, but no justification is published by 31 March 2027.
- Answer: no, this is not compliant, because both must be published.
- Provision: § 1421(2)(b) (L206-207).

### B14. Modification that is not material
- Facts: a large developer corrects spelling in its framework and publishes no justification.
- Answer: no breach of the thirty-day rule, which applies only to a material modification.
- Note: the text does not say who decides what is material or by what measure.
- Provision: § 1421(2)(b) (L204-207).

## C. Transparency reports: § 1421(3)

### C1. Small developer, all seven items, same moment
- Facts: a small developer deploys a new frontier model and at the same moment publishes on its website a report with items (i) to (vii).
- Answer: yes, it is compliant.
- Provision: § 1421(3)(a) "before, or concurrently with" (L208-221).

### C2. Small developer, no report
- Facts: a small developer deploys a new frontier model and publishes no report.
- Answer: yes, it is in breach, because paragraph (a) binds any frontier developer.
- Provision: § 1421(3)(a) (L208-211).

### C3. Report one day after deployment
- Facts: a frontier developer deploys on 10 May 2027 and publishes the complete report on 11 May 2027.
- Answer: yes, it is in breach, because the report is neither before nor concurrent.
- Provision: § 1421(3)(a) (L208-211).

### C4. Report one day before deployment
- Facts: as C3, but the report is published on 9 May 2027.
- Answer: no breach.
- Provision: § 1421(3)(a) (L208-211).

### C5. Later the same day (OPEN)
- Facts: a frontier developer deploys at 09:00 and publishes the complete report at 17:00 on the same day.
- Answer: the text does not clearly say; lean no, it is not concurrent.
- Reading 1: "concurrently" means at the same time as the act of deploying.
- Reading 2, FAVOURS DEVELOPER: publication on the same day, as part of one launch, is concurrent.
- Why: the model was available for eight hours without the report, and the text gives no same-day allowance.
- Provision: § 1421(3)(a) (L208-211).

### C6. One of seven items missing
- Facts: a small developer's report omits the languages the model supports.
- Answer: no, the report is not compliant.
- Provision: § 1421(3)(a) "all of the following" (L211) and (iv) (L217).

### C7. Small developer without the risk summaries
- Facts: a small developer's report has items (i) to (vii) but no summary of catastrophic-risk assessments.
- Answer: yes, it is compliant, because paragraph (b) binds only a large developer.
- Provision: § 1421(3)(b) (L222-225).

### C8. Large developer without the risk summaries
- Facts: as C7, but the developer is large.
- Answer: no, it is not compliant.
- Provision: § 1421(3)(b)(i)-(iv) (L222-233).

### C9. Large developer, one of four summaries missing
- Facts: a large developer's report has items (i) to (vii) and three summaries, but says nothing of the extent to which third-party evaluators were involved.
- Answer: no, it is not compliant.
- Provision: § 1421(3)(b) "all of the following" (L225) and (iii) (L231).

### C10. System card used instead of a separate report
- Facts: a frontier developer publishes all the required information inside a system card on its website before deployment.
- Answer: yes, it is deemed compliant.
- Provision: § 1421(3)(c) (L234-237).

### C11. System card that lacks a required item
- Facts: as C10, but the system card omits the intended uses of the model.
- Answer: no, because the deeming rule covers only a developer that publishes the information described.
- Provision: § 1421(3)(c) (L234-237); § 1421(3)(a)(vi) (L219).

### C12. Substantially modified version
- Facts: a frontier developer deploys a substantially modified version of an existing frontier model with no new report.
- Answer: yes, it is in breach.
- Provision: § 1421(3)(a) (L208-211).

### C13. Modification that is not substantial
- Facts: a frontier developer deploys a slightly modified version of an existing frontier model, and the modification is not substantial.
- Answer: no report is required.
- Note: the Act does not define "substantially modified", and a large developer's own framework must say how it decides, FAVOURS DEVELOPER because the developer sets the test.
- Provision: § 1421(3)(a) (L208-211); § 1421(1)(f) (L190-193).

### C14. Internal use only
- Facts: a large developer uses a new frontier model extensively inside the company and makes it available to no third party.
- Answer: no transparency report is required, because the model has not been deployed.
- Provision: § 1420(5)(a) (L130-132); § 1421(3) (L208-211).

### C15. Outside evaluators only
- Facts: a frontier developer gives a new frontier model to an outside laboratory for the primary purpose of evaluating it.
- Answer: no transparency report is required, because this is not deploying.
- Provision: § 1420(5)(b) (L133-135).

### C16. Early customers who also give feedback
- Facts: a frontier developer gives a new frontier model to ten customers mainly for use in their businesses, and also asks for feedback.
- Answer: yes, a report is required, because evaluation is not the primary purpose.
- Provision: § 1420(5)(a)-(b) (L130-135).

### C17. Model made available only to an affiliate (OPEN)
- Facts: a frontier developer makes a new frontier model available for use only to a sister company under the same parent.
- Answer: the text does not say; lean yes, this is deploying.
- Reading 1: an affiliate is a separate person, so it is a third party.
- Reading 2, FAVOURS DEVELOPER: a third party means someone outside the corporate group.
- Why: the Act defines "affiliate" and groups affiliates with the developer only for revenue, not in the definition of "deploy".
- Provision: § 1420(5)(a) (L130-132); § 1420(1) (L89-91); § 1420(10) (L155-157).

### C18. Report published only on another company's site
- Facts: a frontier developer publishes its complete report only on a model-hosting site that it does not own.
- Answer: no, it is not compliant, because the report must be on "its internet website".
- Provision: § 1421(3)(a) (L210-211).

## D. False statements: § 1421(4)

### D1. Small developer, false statement about catastrophic risk
- Facts: a small developer knowingly makes a materially false statement about catastrophic risk from its frontier model.
- Answer: yes, this is prohibited.
- Provision: § 1421(4)(a)(i) (L238-240).

### D2. Large developer, false statement about following its framework
- Facts: a large developer states that it ran every test its framework requires, knowing it did not, and the falsehood is material.
- Answer: yes, this is prohibited.
- Provision: § 1421(4)(a)(ii) (L241-243).

### D3. Small developer, false statement about a voluntary framework (OPEN)
- Facts: a small developer with a voluntary framework makes a materially false statement about complying with it.
- Answer: not prohibited by (a)(ii), which binds only a large developer; lean yes, prohibited by (a)(i) where the statement is about its management of catastrophic risk.
- Reading 2, FAVOURS DEVELOPER: statements about framework compliance are dealt with only in (a)(ii), so a small developer is outside both.
- Why: a framework is by definition a set of protocols to manage catastrophic risks, and (a)(i) has no exclusion.
- Provision: § 1421(4)(a) (L238-243); § 1420(7) (L141-142).

### D4. Good faith and reasonable
- Facts: a large developer's statement about catastrophic risk was materially false, but made in good faith and reasonable under the circumstances.
- Answer: no violation.
- Provision: § 1421(4)(b) (L244-245).

### D5. Good faith but not reasonable
- Facts: as D4, but the statement was not reasonable under the circumstances.
- Answer: yes, it is a violation, because both conditions are needed.
- Provision: § 1421(4)(b) "and" (L244-245).

### D6. Reasonable but not in good faith
- Facts: as D4, but the statement was not made in good faith, although it would have looked reasonable.
- Answer: yes, it is a violation.
- Provision: § 1421(4)(b) (L244-245).

### D7. False but not material
- Facts: a large developer misstates the date of a catastrophic-risk assessment by one day, and the error is not material.
- Answer: no violation.
- Provision: § 1421(4)(a) "materially" (L238-242).

### D8. True but misleading
- Facts: a large developer's statement about catastrophic risk is literally true but materially misleading, and was not made in good faith.
- Answer: yes, it is a violation.
- Provision: § 1421(4)(a)(i) "false or misleading" (L238-240).

### D9. Statement made privately
- Facts: a frontier developer makes a knowing, materially false statement about catastrophic risk in a private letter to one customer.
- Answer: yes, it is prohibited, because the text is not limited to public statements.
- Provision: § 1421(4)(a)(i) (L238-240).

## E. Redactions: § 1421(5)

### E1. Trade secret, redaction described
- Facts: a large developer redacts from its framework what is necessary to protect a trade secret, and describes the character and justification of the redaction in the published version.
- Answer: yes, the redaction is allowed.
- Provision: § 1421(5)(a)-(b) (L246-256).

### E2. Embarrassment only
- Facts: a frontier developer redacts a test result only because it would harm its reputation.
- Answer: no, the redaction is not allowed, because reputation is not a listed ground.
- Provision: § 1421(5)(a) (L246-251).

### E3. More redacted than necessary
- Facts: a frontier developer redacts a whole page to protect a trade secret that appears in one sentence.
- Answer: no, not beyond what is necessary.
- Provision: § 1421(5)(a) "necessary to protect" (L248).

### E4. Redaction not mentioned
- Facts: a frontier developer makes a proper redaction but the published version does not mention it, and describing it would harm no protected interest.
- Answer: yes, it is in breach.
- Provision: § 1421(5)(b) (L252-255).

### E5. Describing the redaction would itself reveal the secret
- Facts: as E4, but any description would disclose the information being protected.
- Answer: no breach to that extent, FAVOURS DEVELOPER because nobody outside need be told that a description was withheld.
- Provision: § 1421(5)(b) "to the extent permitted by the concerns" (L254-255).

### E6. Unredacted copy destroyed on the last day of five years (OPEN on the start)
- Facts: a frontier developer publishes a redacted document on 10 February 2027 and destroys the unredacted information on 10 February 2032.
- Answer: yes, it is in breach, because the fifth year has not ended.
- Note: the text does not say when the five years start; the date of redacted publication is assumed.
- Provision: § 1421(5)(b) (L256).

### E7. Unredacted copy destroyed the day after five years
- Facts: as E6, but destroyed on 11 February 2032.
- Answer: no breach.
- Provision: § 1421(5)(b) (L256).

### E8. Redacting a quarterly summary to the office (OPEN)
- Facts: a large developer redacts trade secrets from a summary it transmits to the office under § 1422(2).
- Answer: the redaction power does not cover it; lean no, the redaction is not authorised.
- Reading 2, FAVOURS DEVELOPER: a summary leaves things out by nature, so a developer may omit the detail without needing the power.
- Why: the power covers documents published "to comply with this section", and that section is § 1421.
- Provision: § 1421(5)(a) (L246-247); § 1422(2)(a) (L266-275).

## F. Quarterly summaries of internal-use risk: § 1422(2)

### F1. Small developer
- Facts: a small developer assesses catastrophic risk from internal use of its model and sends the office nothing.
- Answer: no breach, because the duty is on a large developer.
- Provision: § 1422(2)(a) (L266-268).

### F2. Large developer, exactly three months later
- Facts: a large developer with a relevant assessment to report sent its last summary on 15 January 2027 and sends the next on 15 April 2027, with no other schedule agreed.
- Answer: yes, it is in time.
- Provision: § 1422(2)(a) "every three months" (L268).

### F3. Large developer, one day more than three months later (OPEN)
- Facts: as F2, but the next summary is sent on 16 April 2027.
- Answer: lean no, it is late.
- Reading 2, FAVOURS DEVELOPER: one summary in each calendar quarter is enough, so 30 June 2027 would be in time.
- Why: the text says "every three months" and does not mention quarters.
- Provision: § 1422(2)(a) (L268).

### F4. Date of the first summary (OPEN)
- Facts: a developer was large on 1 January 2027, has made an assessment, and asks when its first summary is due.
- Answer: the text does not say; lean by 1 April 2027, three months after commencement.
- Reading 2, FAVOURS DEVELOPER: the first period starts at the first assessment or when the office's submission mechanism exists, either of which may be later.
- Why: commencement is the only starting point the text supplies.
- Provision: § 1422(2)(a) (L266-275); bill § 3 (L474-475).

### F5. No assessment made in the period (OPEN)
- Facts: a large developer made no assessment of catastrophic risk from internal use in the last three months and sends nothing.
- Answer: the text does not clearly say; lean no breach of § 1422(2), because there is no assessment to summarise.
- Reading 1, FAVOURS DEVELOPER: "a summary of any assessment" needs an assessment to exist.
- Reading 2: something must be sent every three months, even if it says that no assessment was made.
- Why: "any assessment" is the object of the duty, and this subdivision does not itself require one to be made, although failing to assess may breach the developer's own framework under § 1421(1)(j).
- Provision: § 1422(2)(a) (L266-268); § 1421(1)(j) (L199-201).

### F6. Six-month schedule agreed
- Facts: a large developer requested a reasonable six-month schedule in writing, the office agreed, and the developer sends its summary at six months.
- Answer: yes, it is in time.
- Provision: § 1422(2)(a) (L268-271).

### F7. Six-month schedule requested but not agreed
- Facts: as F6, but the office has not answered the request.
- Answer: no, it is late at six months, because the other schedule must be "agreed upon by the office".
- Provision: § 1422(2)(a) (L268-271).

## G. Incident reporting and the federal route: § 1422(3), (8) and (9)

### G1. Report at 72 hours
- Facts: a small developer determines at 09:00 on 1 March 2027 that a critical safety incident occurred, had no earlier basis for belief, and reports to the office at 09:00 on 4 March 2027.
- Answer: yes, it is in time.
- Provision: § 1422(3)(a) (L280-286).

### G2. Report just after 72 hours
- Facts: as G1, but the report is made at 09:01 on 4 March 2027.
- Answer: no, it is late.
- Provision: § 1422(3)(a) (L280-286).

### G3. Reasonable belief first, determination later (OPEN)
- Facts: a frontier developer learns facts sufficient for a reasonable belief on 1 March at 09:00, determines on 8 March at 09:00 that an incident occurred, and reports on 9 March at 09:00.
- Answer: lean no, it is late, because time ran out on 4 March at 09:00.
- Reading 2, FAVOURS DEVELOPER: the two periods are alternatives joined by "or", so meeting either is enough.
- Why: reading 2 would leave the reasonable-belief period with no effect whenever a developer delays its determination.
- Provision: § 1422(3)(a) (L282-286).

### G4. Imminent risk, disclosed at 24 hours
- Facts: a frontier developer discovers at 09:00 on 3 March 2027 that an incident poses an imminent risk of death, and tells an appropriate authority at 09:00 on 4 March.
- Answer: yes, it is in time.
- Provision: § 1422(3)(b) (L287-292).

### G5. Imminent risk, disclosed after 24 hours
- Facts: as G4, but the authority is told at 09:01 on 4 March.
- Answer: yes, it is in breach, whether the developer is large or small.
- Provision: § 1422(3)(b) (L287-292).

### G6. No other law requires the disclosure (OPEN)
- Facts: as G5, and no other law requires the developer to tell any authority.
- Answer: lean yes, it is still in breach.
- Reading 2, FAVOURS DEVELOPER: "and as required by law" limits the duty to cases where some other law already requires disclosure.
- Why: the sentence opens with "shall disclose", and reading 2 would leave the paragraph adding almost nothing.
- Provision: § 1422(3)(b) (L289-292).

### G7. Federal route, all steps taken
- Facts: the office has designated a federal rule by regulation, a frontier developer has declared its intent to the office, and it meets the federal rule in full and sends the office concurrent copies.
- Answer: yes, it is deemed compliant with § 1422(3).
- Provision: § 1422(9)(a), (b)(i) and (b)(iii) (L350-363, L368-371).

### G8. Federal rule followed but no declaration
- Facts: as G7, but the developer never declared its intent, and it did not report to the office under § 1422(3).
- Answer: no, it is not deemed compliant.
- Provision: § 1422(9)(a)-(b) "after a frontier developer has declared" (L350-356).

### G9. Federal rule not designated
- Facts: a frontier developer declared its intent and follows a federal guidance document that the office has not designated.
- Answer: no, it is not deemed compliant.
- Provision: § 1422(8) (L338-349); § 1422(9)(a) (L352-354).

### G10. Federal route and the other duties
- Facts: a large developer on the federal route stops sending its three-monthly internal-use summaries.
- Answer: yes, it is in breach, because the route covers only subdivision three.
- Provision: § 1422(9)(b)(i) (L357-358); § 1422(2)(a) (L266-268).

### G11. Federal route and the 24-hour disclosure (OPEN)
- Facts: a developer on the federal route meets a designated federal rule that has no 24-hour disclosure, and does not disclose an imminent risk within 24 hours.
- Answer: lean no breach, FAVOURS DEVELOPER, because it is deemed compliant with "subdivision three", which includes paragraph (b).
- Reading 2: it is deemed compliant only "to the extent" it meets the federal standard, so a duty the federal rule does not contain is not displaced.
- Why: "to the extent" measures how far the developer meets the federal standard, not how far that standard matches subdivision three; but a rule with no 24-hour counterpart may not qualify for designation under § 1422(8)(a)(i).
- Provision: § 1422(9)(b)(i) (L357-361); § 1422(8)(a)(i) (L341-344).

### G12. Federal standard missed
- Facts: a frontier developer on the federal route fails to meet the designated federal rule.
- Answer: yes, that is itself a violation of the article.
- Provision: § 1422(9)(b)(ii) (L364-367).

### G13. Copy sent to the office a day after the federal filing
- Facts: a developer on the federal route sends a required incident report to the federal authority on 5 June and the copy to the office on 6 June.
- Answer: no, this is not compliant, because copies must be sent concurrently.
- Provision: § 1422(9)(b)(iii) (L368-371).

### G14. After the declaration is revoked
- Facts: a developer revokes its declaration on 1 July 2027, and on 2 July determines that an incident occurred and reports it only to the federal authority.
- Answer: yes, it is in breach once 72 hours pass, because the deemed compliance has ended.
- Provision: § 1422(9)(b)(i) "until" (L361-363); § 1422(3)(a) (L280-286).

## H. Penalties under § 1427(1)

### H1. Large developer, first violation
- Facts: a large developer fails to publish a framework, and this is its first violation.
- Answer: reached, with a ceiling of $1,000,000.
- Provision: § 1427(1) (L393-399).

### H2. Large developer, second violation
- Facts: as H1, but it is the developer's second violation.
- Answer: reached, with a ceiling of $3,000,000.
- Provision: § 1427(1) (L395-397).

### H3. Three violations together (OPEN on counting)
- Facts: a large developer has three separate violations and no earlier ones.
- Answer: a combined ceiling of $7,000,000, being 1 + 3 + 3.
- Note: the text does not say whether "subsequent" needs an earlier finding of violation, which would give $3,000,000 (1 + 1 + 1), FAVOURS DEVELOPER, or whether violations of different kinds count together.
- Provision: § 1427(1) (L394-397).

### H4. Small developer, no transparency report
- Facts: a small developer breaches § 1421(3)(a) by publishing no report.
- Answer: breach yes, reached by § 1427(1) no, FAVOURS DEVELOPER, because only "a large frontier developer" is named.
- Provision: § 1427(1) (L397); § 1421(3)(a) (L208-211).

### H5. Small developer, false statement
- Facts: a small developer breaches § 1421(4)(a)(i).
- Answer: breach yes, reached no, FAVOURS DEVELOPER.
- Provision: § 1427(1) (L397-400); § 1421(4)(a)(i) (L238-240).

### H6. Small developer, incident not reported
- Facts: a small developer breaches § 1422(3)(a) by never reporting an incident.
- Answer: breach yes, reached no, FAVOURS DEVELOPER.
- Provision: § 1427(1) (L397-402); § 1422(3)(a) (L280-286).

### H7. Large developer, false statement
- Facts: a large developer breaches § 1421(4), and the good-faith exception does not apply.
- Answer: reached.
- Provision: § 1427(1) (L399-400).

### H8. Large developer, incident report late
- Facts: a large developer reports a critical safety incident to the office after 80 hours.
- Answer: reached, because it did not report "as required by" § 1422.
- Provision: § 1427(1) (L400-402); § 1422(3)(a) (L280-286).

### H9. Large developer misses the 24-hour disclosure (OPEN)
- Facts: a large developer reports an incident to the office within 72 hours but never makes the 24-hour disclosure of an imminent risk to an appropriate authority.
- Answer: lean yes, it is reached.
- Reading 1: telling an authority about an incident is reporting it, and § 1427(1) refers to the whole of § 1422, not only to subdivision 3(a).
- Reading 2, FAVOURS DEVELOPER: paragraph (a) says "report" and paragraph (b) says "disclose", so "fails to report an incident" covers paragraph (a) only, and a penalty clause should not be stretched.
- Why: the section is headed "Reporting", paragraph (a) is made "subject to paragraph (b)", and nothing in § 1427(1) limits the report to one made to the office.
- Provision: § 1427(1) (L400-402); § 1422(3)(a)-(b) (L280-292).

### H10. Small developer misses the 24-hour disclosure
- Facts: as H9, but the developer is small.
- Answer: breach yes, reached no on either reading, FAVOURS DEVELOPER.
- Provision: § 1427(1) (L397); § 1422(3)(b) (L287-292).

### H11. Large developer breaks its own framework
- Facts: a large developer does not carry out a mitigation its framework requires.
- Answer: reached.
- Provision: § 1427(1) (L402).

### H12. Large developer, incomplete report
- Facts: a large developer publishes a transparency report on time but leaves out one required item.
- Answer: reached, because the document published is not "compliant".
- Provision: § 1427(1) (L397-399).

### H13. Large developer, report published late (OPEN)
- Facts: a large developer publishes a complete transparency report one week after deployment.
- Answer: lean yes, it is reached.
- Reading 2, FAVOURS DEVELOPER: a compliant document has now been published, so there is no failure to publish.
- Why: what was required was publication before or at deployment, and that did not happen.
- Provision: § 1427(1) (L397-399); § 1421(3) (L208-225).

### H14. Large developer, three-monthly summary not sent
- Facts: a large developer does not transmit a summary that is due under § 1422(2).
- Answer: reached, as a failure to transmit a required document.
- Provision: § 1427(1) (L397-399); § 1422(2)(a) (L266-268).

### H15. Large developer misses only the annual review
- Facts: a large developer does not review its framework for two years, its framework sets no review date, and nothing needed updating.
- Answer: breach yes, reached no, FAVOURS DEVELOPER, because a review is not a document and is not otherwise listed.
- Note: if the framework itself promises a yearly review, the failure is reached as non-compliance with its own framework.
- Provision: § 1421(2)(a) (L202-203); § 1427(1) (L397-402).

### H16. Large developer destroys unredacted information early
- Facts: a large developer destroys the unredacted information after two years.
- Answer: breach yes, reached no, FAVOURS DEVELOPER, because retention is not listed.
- Provision: § 1421(5)(b) (L256); § 1427(1) (L397-402).

### H17. Federal standard missed in a way that is not a reporting failure (OPEN)
- Facts: a large developer on the federal route reports every incident properly but breaks a record-keeping requirement in the designated federal rule.
- Answer: violation yes; lean not reached by § 1427(1), FAVOURS DEVELOPER.
- Reading 2: § 1422(9)(b)(ii) makes the failure "a violation of this article", and § 1427 is headed "Violations", so the penalty follows.
- Why: § 1427(1) penalises listed failures, not every violation of the article.
- Provision: § 1422(9)(b)(ii) (L364-367); § 1427(1) (L393-402).

### H18. Customer sues under the Act
- Facts: a customer harmed by a large developer's breach sues under this article.
- Answer: no, the article creates no private right of action, although it leaves remedies under other law in place.
- Provision: § 1427(2) (L403-405); § 1424 (L377-381).

## I. Disclosure statement: § 1428

### I1. Large developer, no statement
- Facts: a large developer operates a frontier model partly in New York with no disclosure statement filed.
- Answer: yes, it is in breach.
- Provision: § 1428(1) (L410-414).

### I2. Small developer, no statement
- Facts: as I1, but the developer is small.
- Answer: no breach of § 1428(1).
- Provision: § 1428(1) "no large frontier developer" (L411).

### I3. Statement filed but share not paid
- Facts: a large developer has a current statement on file but has not paid its assessed share, which is overdue.
- Answer: yes, it is in breach, because both are required.
- Provision: § 1428(1) (L413-414).

### I4. Newly large developer on its first day (OPEN)
- Facts: a developer becomes large on 1 January 2028, is already operating its model in New York, and has filed nothing that day.
- Answer: lean yes, it is in breach from 1 January 2028.
- Reading 2, FAVOURS DEVELOPER: the office may set a filing period under its power over form and manner, or by rule, and until then immediate filing is not expected.
- Why: § 1428(1) prohibits operating without a current statement and gives no period of grace.
- Provision: § 1428(1)-(2) (L410-417); § 1420(10) (L155-157).

### I5. Two-year renewal, last day
- Facts: a statement was filed on 10 January 2027, nothing has changed, and it is renewed on 10 January 2029.
- Answer: yes, it is in time.
- Provision: § 1428(2) "every two years" (L417).

### I6. Two-year renewal, one day late
- Facts: as I5, but not renewed by 11 January 2029.
- Answer: no, the statement is no longer current.
- Provision: § 1428(1)-(2) (L413, L417).

### I7. Model ownership transferred
- Facts: a statement was filed on 10 January 2027 and ownership of the frontier model is transferred on 1 June 2027.
- Answer: yes, renewal is required because of the transfer, without waiting for 2029.
- Note: the text does not say how many days are allowed, or whether the old or the new owner must renew.
- Provision: § 1428(2) (L417-420).

### I8. Material change to the information
- Facts: a large developer moves its principal place of business, and the change is material.
- Answer: yes, renewal is required because of the change, and the text gives no number of days.
- Provision: § 1428(2) (L418-420); § 1428(3)(b) (L424-425).

### I9. Change that is not material
- Facts: the suite number of one New York office changes, and the change is not material.
- Answer: no renewal is required before the two years end.
- Provision: § 1428(2) (L418-419).

### I10. Private company, exactly five percent
- Facts: a privately held large developer with a privately held parent has a holder who beneficially owns exactly 5 percent at filing.
- Answer: yes, the holder must be listed.
- Provision: § 1428(3)(c) "five percent or greater" (L426-430).

### I11. Private company, just under five percent
- Facts: as I10, but the holder has 4.99 percent and never had more.
- Answer: no, the holder need not be listed.
- Provision: § 1428(3)(c) (L426-430).

### I12. Former five-percent holder, inside five years
- Facts: a privately held large developer files on 10 January 2027, and a former 6 percent holder sold out on 11 January 2022.
- Answer: yes, the former holder must be listed.
- Provision: § 1428(3)(c) (L430-432).

### I13. Former five-percent holder, outside five years
- Facts: as I12, but the holder sold out on 9 January 2022.
- Answer: no, the former holder need not be listed.
- Provision: § 1428(3)(c) (L430-432).

### I14. Public company, exactly fifty percent
- Facts: a publicly traded large developer with no parent has a holder who beneficially owns exactly 50 percent at filing.
- Answer: yes, the holder must be listed.
- Provision: § 1428(3)(c) "fifty percent or greater" (L432-436).

### I15. Public company, just under fifty percent
- Facts: as I14, but the holder has 49.99 percent.
- Answer: no, the holder need not be listed, FAVOURS DEVELOPER because few public companies have such a holder.
- Provision: § 1428(3)(c) (L432-436).

### I16. Private developer with a publicly traded parent (OPEN)
- Facts: a privately held large developer has a publicly traded ultimate parent, and an outside holder has 10 percent of the developer.
- Answer: lean yes, the 10 percent holder must be listed.
- Reading 2, FAVOURS DEVELOPER: the sentence about public parents replaces the five percent list with the fifty percent list.
- Why: the first sentence applies if the developer "or" its parent is privately held, the second adds a list, and nothing says that the second displaces the first.
- Note: "such owner" in the second sentence has no clear referent and is read as the large frontier developer.
- Provision: § 1428(3)(c) (L426-436).

### I17. Two contacts instead of three
- Facts: a large developer's statement names a point of contact and a secondary contact only.
- Answer: no, it is incomplete, because a tertiary contact is also required.
- Provision: § 1428(3)(d) (L437-440).

### I18. Size of the fee
- Facts: a large developer asks what its share for 2027 will be.
- Answer: the text does not say; it is a pro rata share of the department's cost of administering the article, and neither the basis for sharing nor the due date is given.
- Provision: § 1428(4) (L441-445).

### I19. Small developer and the fee
- Facts: a small developer asks whether it must pay a share.
- Answer: no, only large developers are assessed.
- Provision: § 1428(4) (L441).

### I20. What the office publishes
- Facts: a large developer files a statement and asks whether its name and its contacts' details will be published.
- Answer: name yes, contact information no.
- Note: the text does not say whether the ownership lists are published, and no provision of this article exempts the statement from disclosure as § 1422(6) exempts incident reports.
- Provision: § 1428(6) (L457-460); § 1422(6) (L313-317).

### I21. Ten days without a statement
- Facts: a large developer first operates its model in New York on 1 March 2027 and files on 11 March 2027, and the office acts after notice and hearing.
- Answer: $10,000, for the ten days 1 to 10 March.
- Note: counting the filing day as well would give $11,000, and the text does not settle it.
- Provision: § 1428(5)(a) (L446-455).

### I22. Filed before first operating
- Facts: as I21, but the statement is filed on 28 February 2027.
- Answer: $0.
- Provision: § 1428(1) (L410-414); § 1428(5)(a) (L453-455).

### I23. No hearing held
- Facts: as I21, but the office levies the penalty without notice or a hearing.
- Answer: no, it may not.
- Provision: § 1428(5) "after notice and hearing" (L451).

### I24. False information corrected after fourteen days (OPEN on the start)
- Facts: a large developer files false information on 1 April 2027 and corrects it on 15 April 2027.
- Answer: lean $14,000, counting 1 to 14 April.
- Reading 2, FAVOURS DEVELOPER: a failure to correct starts only when the developer knows, or is told, that the information is false.
- Why: the text has no knowledge condition.
- Provision: § 1428(5)(a) (L448-455).

### I25. Share not paid on time
- Facts: a large developer with a current and accurate statement is 20 days late in paying an assessment of $50,000.
- Answer: $50,000 and no daily penalty, because the daily penalty covers only failing to file and failing to correct false information.
- Provision: § 1428(5)(a)-(b) (L453-456).

### I26. Small developer and the daily penalty (OPEN)
- Facts: a small developer operates a frontier model partly in New York with no statement filed.
- Answer: lean no, the daily penalty does not reach it.
- Reading 1, FAVOURS DEVELOPER: the penalty is for lacking a disclosure "as required by this section", and the section requires one only of a large developer.
- Reading 2: subdivision 5 says "any person" and "a large frontier model", a phrase the Act does not define, so it may reach any person running a big enough model.
- Why: a person who was not required to file has not failed to file "as required".
- Provision: § 1428(5) (L446-455); § 1428(1) (L410-414).

### I27. Customer running a large developer's model (OPEN)
- Facts: a business that is not a frontier developer operates a large developer's model in New York, and the large developer has filed nothing.
- Answer: lean no, the daily penalty does not reach the business.
- Reading 2: "any person" who "operates" the model without a current disclosure on file is covered.
- Why: as in I26, the filing duty is the developer's.
- Provision: § 1428(5) (L446-455).

### I28. Model operated wholly in New York (OPEN)
- Facts: a large developer with no statement develops, deploys and operates its model entirely within New York.
- Answer: lean yes, the daily penalty reaches it.
- Reading 2, FAVOURS DEVELOPER: subdivision 5 says "in part in New York state", while subdivision 1 says "in whole or in part", so a model wholly in New York is outside the penalty.
- Why: what is done wholly in the state is also done in part there, and the other reading has no evident purpose.
- Provision: § 1428(5) (L446-447); § 1428(1) (L412-413).

### I29. Missing statement and the § 1427(1) penalty (OPEN)
- Facts: a large developer never files its statement, and the attorney general sues under § 1427(1) as well.
- Answer: lean yes, it is also reached by § 1427(1).
- Reading 2, FAVOURS DEVELOPER: § 1427(1) says "publish or transmit" and § 1428 says "file", and § 1428(5) has its own penalty, so that penalty is the only one.
- Why: filing with the office is a way of transmitting a document to it, and § 1428(5) is "in addition to any other penalty" under the article.
- Provision: § 1427(1) (L397-399); § 1428(5) (L450-451).

## Where the text is most open

- The reach of the penalties: H9 (24-hour disclosure), H17 (federal standard), I26 to I29 ("any person", "large frontier model", "in part", "file" against "transmit").
- When time starts and how it is counted: B9, E6, F3, F4, G3, I4, I7, I8 and I24.
- Whether a duty with nothing to report or nothing done is met by silence or a disclaimer: B5 and F5.
