# Independent answers for P7: GDPR Articles 60 to 67 (written from the text alone, before any file of the deposit was opened)

Source: `inputs/eu-gdpr-2016-679-consolidated-20160504.txt`, lines 762-849.
Nothing else was read in Phase 1 except P7-BRIEF.md, ENCODING-GUIDE.md and PLAN-P1.md (sections 2 and 6).

## Conventions I apply to every question

- **C1 Periods.** A period of N days or weeks that runs "after" or "of" an event on date D ends on D + N days (weeks are 7 days).
  An act on that last day is in time; the day after is late.
  The text does not say whether the day of the event itself counts; I count from the day after D.
  One month: the same-numbered day of the next month; where there is none, the last day of that month (the text is silent on month-end, so questions on that are marked AMBIGUOUS).
- **C2 Majorities.** N is the number of members of the Board (its size is fixed outside P7's text, so it is an input), V the votes in favour.
  "Simple majority of the members": 2V > N, so exactly half is NOT a majority.
  "Two-thirds majority of the members": 3V >= 2N (at least two thirds; exactly two thirds suffices).
  Abstentions and absences count as not in favour, because the text says "of the members of the Board", not of those voting.
- **C3 FALSE and NOTHING** follow the brief of 2026-10-29 and the Guide's rulings: FALSE only where the text says no in its own words (including a failed "where"/"if"/"unless" condition, ruling (b), and a closed "only" list, and a flat negative); NOTHING for silent, list not closed, includes, undefined term, points outside the text, limited by its own wording.
- **C4 Obligations.** "Shall" with no time limit and no stated consequence cannot be breached on any facts: the outcome is FULFILLED once done and "still owed" before.
  Where the text gives a day-count the outcome after the last day is BREACH.
- **Tags.** [AMBIGUOUS] = I say which way I read it and why; [FORK-ii] = a "may" gated by "where"/"with" etc., where the brief leaves JUST FALSE or NOTHING to the encoder: I give my reading, a failure here is a finding for triage, not necessarily an error.
- **Dates** are all in 2027 (not a leap year).
  Reference arithmetic (my own): 1 March 2027 + 14 days = 15 March; + 28 = 29 March; + 56 = 26 April; + 98 = 7 June.
  10 March 2027 + one month = 10 April; + two months = 10 May; + two months and 14 days = 24 May; + three months = 10 June.

---

## Article 60

**Q1** Art 60(1), first sentence. Words: "shall cooperate with the other supervisory authorities concerned in accordance with this Article in an endeavour to reach consensus". Facts: a lead authority and the authorities concerned. Is the lead authority under a duty to cooperate with the authorities concerned? Expected: TRUE (a duty; "shall").

**Q2** Art 60(1), second sentence. Words: "The lead supervisory authority and the supervisory authorities concerned shall exchange all relevant information with each other." Is an authority concerned under a duty to exchange relevant information with the lead authority? Expected: TRUE.

**Q3** Art 60(1). Words: "in an endeavour to reach consensus". The cooperation ends without consensus although the lead authority cooperated. Is the lead authority in breach of Art 60(1)? Expected: NOTHING (silent: the duty is an endeavour; the text states no consequence for failing to reach consensus).

**Q4** Art 60(2). Words: "may request at any time other supervisory authorities concerned to provide mutual assistance pursuant to Article 61". The draft decision has already been submitted. May the lead authority still request mutual assistance from an authority concerned? Expected: TRUE ("at any time").

**Q5** Art 60(2). Words: "other supervisory authorities concerned". The request goes to an authority that is not an authority concerned. Does Art 60(2) grant the request? Expected: NOTHING (limited by its own wording: the grant names authorities concerned; the text does not say "only", and Art 61(1) is a separate source).

**Q6** Art 60(2). Words: "may conduct joint operations pursuant to Article 62, in particular for carrying out investigations or for monitoring". The joint operation is a joint enforcement measure, not an investigation and not monitoring. May the lead authority conduct it under Art 60(2)? Expected: TRUE ("in particular" gives examples; it does not narrow the grant).

**Q7** Art 60(3), first sentence. Words: "shall, without delay, communicate the relevant information on the matter to the other supervisory authorities concerned". The lead authority has communicated the relevant information. Expected obligation outcome: FULFILLED.

**Q8** Art 60(3), same words. The lead authority has not yet communicated; no day-count is in the text. Expected: still owed (no deadline in days, so no BREACH path).

**Q9** Art 60(3). Words: "without delay". The lead authority communicated 30 days after it had the information. Was that "without delay"? Expected: NOTHING (undefined term).

**Q10** Art 60(3), second sentence. Words: "shall without delay submit a draft decision to the other supervisory authorities concerned for their opinion". The draft decision has been submitted. Expected obligation outcome: FULFILLED; if not yet submitted: still owed.

**Q11** Art 60(4). Words: "within a period of four weeks after having been consulted in accordance with paragraph 3". Consulted on 1 March 2027; an authority concerned expresses a relevant and reasoned objection on 29 March 2027 (28 days). Is it within the four weeks? Expected: TRUE (last day of the period). [AMBIGUOUS: the text does not say whether the day of consultation counts; I count from the next day.]

**Q12** Art 60(4). Same words. Consulted 1 March 2027; objection on 30 March 2027 (29 days). Within the four weeks? Expected: FALSE (one day over; the "where ... within a period" condition fails).

**Q13** Art 60(4). Words: "the lead supervisory authority shall, if it does not follow the relevant and reasoned objection ... submit the matter to the consistency mechanism referred to in Article 63". An in-time objection; the lead authority does not follow it. Must it submit the matter to the consistency mechanism? Expected: TRUE (duty arises).

**Q14** Art 60(4). Words: "or is of the opinion that the objection is not relevant or reasoned". An in-time objection; the lead authority is of the opinion that it is not reasoned (and does not follow it). Must it submit? Expected: TRUE.

**Q15** Art 60(4). Words: "shall, if it does not follow the relevant and reasoned objection or is of the opinion". An in-time objection; the lead authority follows it in full and is not of the opinion that it is irrelevant or unreasoned. Does the duty to submit to the consistency mechanism arise? Expected: FALSE ("if" fails; Art 60(5) governs instead).

**Q16** Art 60(4). Words: "Where any of the other supervisory authorities concerned". Three authorities concerned; only one of them objected, in time; the lead authority does not follow. Is that enough to trigger the duty to submit? Expected: TRUE ("any of").

**Q17** Art 60(4). No authority concerned objected. Does the duty to submit to the consistency mechanism arise? Expected: FALSE (no objection, so the "where" fails).

**Q18** Art 60(4). Words: "within a period of four weeks". The objection arrived on day 29 and the lead authority does not follow it. Does the Art 60(4) duty to submit arise? Expected: FALSE (outside the period).

**Q19** Art 60(5). Words: "Where the lead supervisory authority intends to follow the relevant and reasoned objection made, it shall submit to the other supervisory authorities concerned a revised draft decision for their opinion." The lead authority intends to follow the objection. Must it submit a revised draft? Expected: TRUE.

**Q20** Art 60(5). The lead authority does not intend to follow the objection. Does the duty to submit a revised draft arise? Expected: FALSE ("where" fails).

**Q21** Art 60(5). Words: "That revised draft decision shall be subject to the procedure referred to in paragraph 4 within a period of two weeks." Revised draft consulted on 1 March 2027; an objection on 15 March 2027 (14 days). Within the revised period? Expected: TRUE.

**Q22** Art 60(5). Same words. Objection on 16 March 2027 (15 days). Within? Expected: FALSE.

**Q23** Art 60(5). Same words. Objection to the revised draft on 29 March 2027, which would have been in time for an original draft (four weeks). Within the revised draft's period? Expected: FALSE (the period for a revised draft is two weeks).

**Q24** Art 60(6). Words: "Where none of the other supervisory authorities concerned has objected to the draft decision submitted by the lead supervisory authority within the period referred to in paragraphs 4 and 5". Original draft consulted 1 March 2027; no objection from anyone; the question is asked on 30 March 2027. Are the authorities deemed in agreement? Expected: TRUE.

**Q25** Art 60(6). Same facts, asked on 29 March 2027 (the last day of the period). Deemed in agreement? Expected: FALSE (the period has not yet run out, so it is not yet true that none has objected within it). [AMBIGUOUS: a reader could say deemed from the end of day 28; I read the deeming as arising after the period.]

**Q26** Art 60(6). Words: "Where none of". Three authorities concerned; one objected in time. Deemed in agreement? Expected: FALSE.

**Q27** Art 60(6). Revised draft consulted 1 March 2027; no objection; asked on 16 March 2027. Deemed in agreement? Expected: TRUE (the period for a revised draft is two weeks).

**Q28** Art 60(6). Same, asked on 15 March 2027. Deemed in agreement? Expected: FALSE (still within the two weeks).

**Q29** Art 60(6). Words: "shall be deemed to be in agreement with that draft decision and shall be bound by it". Once deemed in agreement, is the lead authority bound by the draft decision? Expected: TRUE; is each authority concerned bound? TRUE.

**Q30** Art 60(6). Words: "has objected ... within the period". The only objection arrived on day 29 (outside the period); asked on day 30. Deemed in agreement? Expected: TRUE (an objection outside the period does not count).

**Q31** Art 60(7). Words: "shall adopt and notify the decision to the main establishment or single establishment of the controller or processor". The lead authority notified the controller's main establishment. Duty fulfilled? Expected: FULFILLED.

**Q32** Art 60(7). Same words. The lead authority notified only a branch that is neither the main nor the single establishment. Duty fulfilled? Expected: still owed (the text names the main or single establishment only for this duty).

**Q33** Art 60(7). Words: "inform the other supervisory authorities concerned and the Board of the decision in question, including a summary of the relevant facts and grounds". Informed the authorities concerned and the Board, with a summary. Expected: FULFILLED; informed the authorities but not the Board: still owed.

**Q34** Art 60(7), last sentence. Words: "The supervisory authority with which a complaint has been lodged shall inform the complainant on the decision." Is the authority with which the complaint was lodged under a duty to inform the complainant? Expected: TRUE.

**Q35** Art 60(8). Words: "where a complaint is dismissed or rejected, the supervisory authority with which the complaint was lodged shall adopt the decision". A complaint is dismissed. Is the decision adopted by the authority with which it was lodged? Expected: TRUE.

**Q36** Art 60(8). Same words. The complaint is dismissed and the lead authority is a different authority. Does the lead authority adopt the decision? Expected: FALSE ("By derogation from paragraph 7").

**Q37** Art 60(8). Words: "dismissed or rejected". The complaint is rejected (not dismissed). Does Art 60(8) apply? Expected: TRUE.

**Q38** Art 60(8). The complaint is upheld and acted on in full. Does Art 60(8) apply? Expected: FALSE.

**Q39** Art 60(8). Words: "notify it to the complainant and shall inform the controller thereof". Must the authority notify the complainant and inform the controller? Expected: TRUE for both.

**Q40** Art 60(8). Words: "shall inform the controller thereof". Must the authority also inform the processor? Expected: NOTHING (limited by its own wording: "the controller"; contrast Art 60(9), which says "the controller or processor").

**Q41** Art 60(9). Words: "agree to dismiss or reject parts of a complaint and to act on other parts of that complaint, a separate decision shall be adopted for each of those parts of the matter". A complaint is dismissed in part and acted on in part, by agreement. How many decisions? Expected: 2.

**Q42** Art 60(9). A complaint is dismissed in full. How many decisions does Art 60(9) require? Expected: Art 60(9) does not apply (FALSE); one decision under Art 60(8).

**Q43** Art 60(9). Words: "The lead supervisory authority shall adopt the decision for the part concerning actions in relation to the controller". Part acted on: adopted by the lead authority? Expected: TRUE.

**Q44** Art 60(9). Words: "the supervisory authority of the complainant shall adopt the decision for the part concerning dismissal or rejection of that complaint". Dismissal part: adopted by the complainant's authority? Expected: TRUE. Adopted by the lead authority? Expected: FALSE.

**Q45** Art 60(9). Words: "shall notify it to that complainant and shall inform the controller or processor thereof". Dismissal part: is a processor informed? Expected: TRUE (here "controller or processor").

**Q46** Art 60(9). Words: "Where the lead supervisory authority and the supervisory authorities concerned agree". They do not agree to dismiss any part. Does the two-decision rule apply? Expected: FALSE ("where" fails).

**Q47** Art 60(9). Words: "shall notify it to the main establishment or single establishment of the controller or processor on the territory of its Member State". The controller-part decision is notified to the controller's main establishment on the territory of the lead authority's Member State. Duty fulfilled? Expected: FULFILLED.

**Q48** Art 60(10). Words: "After being notified of the decision of the lead supervisory authority pursuant to paragraphs 7 and 9, the controller or processor shall take the necessary measures to ensure compliance with the decision". A controller has been notified of the lead authority's decision under paragraph 7. Does the duty to take the necessary measures arise? Expected: TRUE.

**Q49** Art 60(10). Same words. The controller has not yet been notified. Does the duty arise? Expected: FALSE ("After being notified").

**Q50** Art 60(10). Same words, a processor notified of a paragraph 9 decision. Duty arises? Expected: TRUE.

**Q51** Art 60(10). Words: "decision of the lead supervisory authority pursuant to paragraphs 7 and 9". The controller has been given a dismissal decision under paragraph 8 by the complainant's authority. Does Art 60(10)'s duty arise? Expected: NOTHING (limited by its own wording: the duty follows a notification of "the decision of the lead supervisory authority pursuant to paragraphs 7 and 9"). [AMBIGUOUS: reading the "After being notified" gate as a "when" condition would make it FALSE; I read it as a scope limit with no "only", periods ruling (c), so NOTHING.]

**Q52** Art 60(10). Words: "as regards processing activities in the context of all its establishments in the Union". The controller has an establishment in another Member State. Are processing activities in the context of that establishment covered? Expected: TRUE.

**Q53** Art 60(10). Same words. The controller also has an establishment outside the Union. Are processing activities in the context of that establishment covered by this duty? Expected: NOTHING (limited by its own wording: "in the Union"; the text is silent on non-Union establishments).

**Q54** Art 60(10). Words: "The controller or processor shall notify the measures taken for complying with the decision to the lead supervisory authority, which shall inform the other supervisory authorities concerned." Measures notified to the lead authority. Expected obligation outcome: FULFILLED. Measures notified only to some other authority concerned: still owed.

**Q55** Art 60(10). The controller was notified on 1 March 2027 and by 1 March 2028 has taken no measure. Outcome? Expected: still owed (no deadline, no consequence stated; no BREACH path).

**Q56** Art 60(10). Words: "which shall inform the other supervisory authorities concerned". Does the lead authority, after receiving the measures, have a duty to inform the other authorities concerned? Expected: TRUE.

**Q57** Art 60(11). Words: "Where, in exceptional circumstances, a supervisory authority concerned has reasons to consider that there is an urgent need to act in order to protect the interests of data subjects, the urgency procedure referred to in Article 66 shall apply." Exceptional circumstances; an authority concerned has such reasons. Does Article 66 apply? Expected: TRUE.

**Q58** Art 60(11). No exceptional circumstances. Does the urgency procedure apply under Art 60(11)? Expected: FALSE (condition fails).

**Q59** Art 60(11). The authority concerned has no reasons to consider there is an urgent need. Applies? Expected: FALSE.

**Q60** Art 60(11) with Art 66(1). Words (60(11)): "protect the interests of data subjects"; (66(1)): "protect the rights and freedoms of data subjects". An authority concerned has reasons to consider that an urgent need exists to protect the interests (not shown to be rights and freedoms) of data subjects. Does Art 60(11) send the matter to Art 66? Expected: TRUE (60(11) says "shall apply"). [AMBIGUOUS: Art 66(1)'s own power uses a narrower phrase; I read 60(11) as a trigger on its own words, and leave whether the 66(1) power is then available to Q219 and Q220.]

**Q61** Art 60(12). Words: "shall supply the information required under this Article to each other by electronic means, using a standardised format". The information is supplied electronically and in a standardised format. Duty met? Expected: TRUE.

**Q62** Art 60(12). Supplied electronically but not in a standardised format. Met? Expected: FALSE.

**Q63** Art 60(12). Supplied in a standardised format but on paper. Met? Expected: FALSE.

---

## Article 61

**Q64** Art 61(1). Words: "Mutual assistance shall cover, in particular, information requests and supervisory measures". Is an information request covered? Expected: TRUE.

**Q65** Art 61(1). Words: "such as requests to carry out prior authorisations and consultations, inspections and investigations". Is a request to carry out an inspection covered? Expected: TRUE. A request to carry out an investigation? TRUE. A request to carry out a prior authorisation? TRUE.

**Q66** Art 61(1). A request to translate a document. Covered by mutual assistance? Expected: NOTHING (list not closed: "in particular", "such as").

**Q67** Art 61(1). Words: "Supervisory authorities shall provide each other with relevant information and mutual assistance". Is a supervisory authority under a duty to provide relevant information to another? Expected: TRUE.

**Q68** Art 61(2). Words: "no later than one month after receiving the request". Request received 10 March 2027. What is the last day for the reply? Expected: 10 April 2027.

**Q69** Art 61(2). Request received 10 March 2027; reply sent 10 April 2027. Outcome of the one-month limb? Expected: FULFILLED (in time).

**Q70** Art 61(2). Reply sent 11 April 2027. Outcome? Expected: BREACH (one day over). [AMBIGUOUS: the duty is to "take all appropriate measures required to reply"; I read the deadline as attached to the reply, so a reply after one month is late.]

**Q71** Art 61(2). Request received 31 January 2027. Last day for the reply? Expected: 28 February 2027. [AMBIGUOUS: the text is silent on month-end; I take the last day of the shorter month. A naive "31 February" would roll to 3 March 2027, which I do not read.]

**Q72** Art 61(2). Request received 10 March 2027; no reply yet; asked on 10 April 2027 (the last day). Outcome of the one-month limb? Expected: still owed (not yet breached); from 11 April 2027 it is BREACH (see Q70).

**Q73** Art 61(2). Words: "Such measures may include, in particular, the transmission of relevant information on the conduct of an investigation." Is transmitting information on the conduct of an investigation among the measures? Expected: TRUE. Is some other measure (a hearing of the controller) among them? Expected: NOTHING (list not closed: "in particular").

**Q74** Art 61(3). Words: "Requests for assistance shall contain all the necessary information, including the purpose of and reasons for the request." A request states the purpose but gives no reasons. Does it meet Art 61(3)? Expected: FALSE.

**Q75** Art 61(3). A request states the reasons but no purpose. Meets Art 61(3)? Expected: FALSE.

**Q76** Art 61(3). A request states purpose, reasons and all the other necessary information. Meets Art 61(3)? Expected: TRUE.

**Q77** Art 61(3). Words: "Information exchanged shall be used only for the purpose for which it was requested." The receiving authority uses the information for a different purpose. Is that permitted? Expected: FALSE.

**Q78** Art 61(3). The receiving authority uses the information for the purpose for which it was requested. Does Art 61(3) bar the use? Expected: FALSE (it is within the "only" purpose).

**Q79** Art 61(4). Words: "shall not refuse to comply with the request unless: (a) it is not competent for the subject-matter of the request". The requested authority is not competent for the subject-matter. May it refuse? Expected: TRUE.

**Q80** Art 61(4)(a). Words: "or for the measures it is requested to execute". It is competent for the subject-matter but not for the measures requested. May it refuse? Expected: TRUE.

**Q81** Art 61(4)(b). Words: "compliance with the request would infringe this Regulation or Union or Member State law to which the supervisory authority receiving the request is subject". Compliance would infringe a law of its own Member State. May it refuse? Expected: TRUE.

**Q82** Art 61(4)(b). Compliance would infringe only the law of the requesting authority's Member State, not any law binding the requested authority. May it refuse? Expected: FALSE (the closed list of "unless (a) or (b)" does not cover it).

**Q83** Art 61(4). It is competent and compliance infringes nothing; it simply has a heavy workload. May it refuse? Expected: FALSE.

**Q84** Art 61(4)(b). Compliance would infringe the law of a state outside the Union. May it refuse on that ground? Expected: FALSE (not Union or Member State law, and the list is closed by "unless").

**Q85** Art 61(4)(a) and (b). It is both not competent and compliance would infringe a binding law. May it refuse? Expected: TRUE (either suffices; "or").

**Q86** Art 61(5). Words: "The requested supervisory authority shall provide reasons for any refusal to comply with a request pursuant to paragraph 4." It refused and gave reasons. Expected obligation outcome: FULFILLED. It refused and gave none: still owed.

**Q87** Art 61(5). Words: "shall inform the requesting supervisory authority of the results or, as the case may be, of the progress of the measures taken". It informed the requester of the progress of the measures. Expected: FULFILLED.

**Q88** Art 61(6). Words: "shall, as a rule, supply the information requested by other supervisory authorities by electronic means, using a standardised format". Supplied electronically in a standardised format. Conforms? Expected: TRUE.

**Q89** Art 61(6). Supplied on paper. Is that forbidden? Expected: NOTHING (undefined term: "as a rule" allows exceptions but the text does not say which). [AMBIGUOUS: the other reading is FALSE, because "shall" is flat.]

**Q90** Art 61(7). Words: "Requested supervisory authorities shall not charge a fee for any action taken by them pursuant to a request for mutual assistance." The requested authority charges a fee for an action taken on the request. Permitted? Expected: FALSE.

**Q91** Art 61(7). Words: "Supervisory authorities may agree on rules to indemnify each other for specific expenditure arising from the provision of mutual assistance in exceptional circumstances." They agree rules to indemnify for specific expenditure arising in exceptional circumstances. Permitted? Expected: TRUE.

**Q92** Art 61(7). They agree rules to indemnify for routine expenditure in ordinary circumstances. Does Art 61(7) permit it? Expected: NOTHING (limited by its own wording: "specific expenditure" and "exceptional circumstances"; no "only"). [FORK-ii]

**Q93** Art 61(8). Words: "Where a supervisory authority does not provide the information referred to in paragraph 5 of this Article within one month of receiving the request of another supervisory authority, the requesting supervisory authority may adopt a provisional measure on the territory of its Member State". Request received 10 March 2027; nothing provided by 10 April 2027; the question is asked on 11 April 2027. May the requesting authority adopt a provisional measure? Expected: TRUE.

**Q94** Art 61(8). Same facts, asked on 10 April 2027 (the last day). May it? Expected: FALSE (still within the month). [FORK-ii: my reading is FALSE by the periods ruling, rule (a)/(b); the other reading is NOTHING.]

**Q95** Art 61(8). The requested authority provided the progress information on 5 April 2027. May the requesting authority adopt a provisional measure under Art 61(8)? Expected: FALSE ("where" fails). [FORK-ii]

**Q96** Art 61(8). Words: "on the territory of its Member State". The requesting authority wants the provisional measure to bind on the territory of the requested authority's Member State. Does Art 61(8) grant that? Expected: NOTHING (limited by its own wording).

**Q97** Art 61(8). Words: "the urgent need to act under Article 66(1) shall be presumed to be met". After a provisional measure under Art 61(8), is the urgent need under Art 66(1) presumed met? Expected: TRUE.

**Q98** Art 61(8). Words: "require an urgent binding decision from the Board pursuant to Article 66(2)". Does Art 61(8) say the matter requires an urgent binding decision? Expected: TRUE. Does it say it may be met by an opinion alone? Expected: FALSE for 61(8) (contrast Art 62(7), "an opinion or an urgent binding decision"): see Q131. [AMBIGUOUS: the text says "require an urgent binding decision" and does not add "not an opinion"; I read the required response as a binding decision.]

**Q99** Art 61(9). Words: "The Commission may, by means of implementing acts, specify the format and procedures for mutual assistance". May the Commission specify by implementing act the format of mutual assistance? Expected: TRUE.

**Q100** Art 61(9). Words: "Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 93(2)." An implementing act under 61(9) is adopted by the examination procedure. Compliant? Expected: TRUE. Adopted by another procedure? Expected: FALSE. What the examination procedure involves: NOTHING (points outside the text, Art 93).

---

## Article 62

**Q101** Art 62(1). Words: "shall, where appropriate, conduct joint operations including joint investigations and joint enforcement measures". Joint operation is appropriate. Do the authorities have a duty to conduct it? Expected: TRUE.

**Q102** Art 62(1). A joint operation is not appropriate. Does the duty arise? Expected: FALSE ("where appropriate").

**Q103** Art 62(1). Words: "including joint investigations and joint enforcement measures". Is a joint investigation a joint operation? Expected: TRUE. Is a joint training exercise a joint operation? Expected: NOTHING (list not closed: "including").

**Q104** Art 62(2). Words: "Where the controller or processor has establishments in several Member States". Controller has establishments in 3 Member States. Does an authority of each of those Member States have the right to participate? Expected: TRUE.

**Q105** Art 62(2). Same, one Member State only and no data subjects affected elsewhere. Right to participate? Expected: FALSE (neither limb holds).

**Q106** Art 62(2). Establishments in exactly 2 Member States. Right to participate under the first limb? Expected: NOTHING (undefined term: "several"; the text does not say whether two is several). [AMBIGUOUS: the second limb says "more than one Member State"; the first limb says "several", which I do not equate with two.]

**Q107** Art 62(2). Words: "or where a significant number of data subjects in more than one Member State are likely to be substantially affected by processing operations". A significant number of data subjects in two Member States are likely to be substantially affected; the controller has an establishment in only one Member State. Right to participate for an authority of each of the two Member States? Expected: TRUE.

**Q108** Art 62(2). Data subjects substantially affected only in one Member State (and one establishment). Right to participate? Expected: FALSE.

**Q109** Art 62(2). An authority of a Member State where the controller has no establishment and no data subject is substantially affected asks to participate. Does Art 62(2) give it the right? Expected: NOTHING (limited by its own wording: "each of those Member States"; no "only").

**Q110** Art 62(2), second sentence. Words: "shall invite the supervisory authority of each of those Member States to take part in the joint operations". Does the competent authority have a duty to invite each? Expected: TRUE.

**Q111** Art 62(2). Words: "shall respond without delay to the request of a supervisory authority to participate". A request to participate was received and answered. Obligation outcome: FULFILLED; received and not yet answered: still owed.

**Q112** Art 62(3). Words: "may, in accordance with Member State law, and with the seconding supervisory authority's authorisation, confer powers, including investigative powers on the seconding supervisory authority's members or staff". Member State law allows it and the seconding authority authorises. May it confer powers? Expected: TRUE.

**Q113** Art 62(3). The seconding authority has not authorised. May the host confer powers under this sentence? Expected: FALSE. [FORK-ii: gated by "with ... authorisation"; the other reading is NOTHING.]

**Q114** Art 62(3). Words: "in so far as the law of the Member State of the host supervisory authority permits, allow the seconding supervisory authority's members or staff to exercise their investigative powers in accordance with the law of the Member State of the seconding supervisory authority". Host law permits it. May the host allow it? Expected: TRUE. Host law does not permit it? Expected: FALSE. [FORK-ii]

**Q115** Art 62(3). Words: "Such investigative powers may be exercised only under the guidance and in the presence of members or staff of the host supervisory authority." Seconded staff exercise investigative powers under the guidance and in the presence of host staff. Permitted? Expected: TRUE.

**Q116** Art 62(3). Seconded staff exercise investigative powers in the presence of host staff but not under their guidance. Permitted? Expected: FALSE ("only under the guidance and in the presence").

**Q117** Art 62(3). Seconded staff exercise investigative powers with no host staff present. Permitted? Expected: FALSE.

**Q118** Art 62(3). Words: "The seconding supervisory authority's members or staff shall be subject to the Member State law of the host supervisory authority." Are seconded staff subject to the host's law? Expected: TRUE.

**Q119** Art 62(4). Words: "the Member State of the host supervisory authority shall assume responsibility for their actions, including liability, for any damage caused by them during their operations". Seconded staff cause damage during joint operations. Does the host Member State assume responsibility? Expected: TRUE.

**Q120** Art 62(4). Words: "staff of a seconding supervisory authority". The person who caused the damage is a member (not staff) of the seconding authority. Does Art 62(4) assign responsibility to the host Member State? Expected: NOTHING (limited by its own wording: this paragraph says "staff" where paragraphs 1 and 3 say "members or staff"). [AMBIGUOUS: the other reading treats "staff" as including members; I read the narrower word because the text uses both words elsewhere.]

**Q121** Art 62(5). Words: "The Member State in whose territory the damage was caused shall make good such damage under the conditions applicable to damage caused by its own staff." Does the territorial Member State make good the damage? Expected: TRUE.

**Q122** Art 62(5). Words: "shall reimburse that other Member State in full any sums it has paid". The host Member State has paid 1000 euros to the persons entitled; the seconding Member State has reimbursed 1000. Obligation outcome: FULFILLED.

**Q123** Art 62(5). Same, reimbursed 999. Outcome: still owed ("in full"). There is no deadline, so no BREACH.

**Q124** Art 62(6). Words: "each Member State shall refrain, in the case provided for in paragraph 1, from requesting reimbursement from another Member State in relation to damage referred to in paragraph 4". A Member State requests reimbursement for paragraph 4 damage on a ground other than paragraph 5. Permitted? Expected: FALSE.

**Q125** Art 62(6). Words: "with the exception of paragraph 5". The host requests reimbursement under paragraph 5. Permitted? Expected: TRUE.

**Q126** Art 62(6). Words: "Without prejudice to the exercise of its rights vis-à-vis third parties". May a Member State recover from a third party? Expected: NOTHING (points outside the text: the rights against third parties are not stated here).

**Q127** Art 62(7). Words: "Where a joint operation is intended and a supervisory authority does not, within one month, comply with the obligation laid down in the second sentence of paragraph 2 of this Article, the other supervisory authorities may adopt a provisional measure". The authority did not invite or respond within one month. May another authority adopt a provisional measure in accordance with Article 55? Expected: TRUE.

**Q128** Art 62(7). The authority complied within the month. May the others adopt the provisional measure? Expected: FALSE. [FORK-ii]

**Q129** Art 62(7). Words: "within one month". From which date does the month run? Expected: NOTHING (silent: the text names no start, unlike Art 61(8) "of receiving the request"). With the joint operation having been intended on 10 March 2027 as an assumed start, the last day would be 10 April 2027; a measure on 11 April 2027 is then allowed and one on 10 April 2027 is not. [AMBIGUOUS]

**Q130** Art 62(7). Words: "on the territory of its Member State". The adopting authority applies the measure on its own Member State's territory. Granted? Expected: TRUE. On the territory of the non-complying authority's Member State? Expected: NOTHING. [AMBIGUOUS: "its" is read as the adopting authority's, as in Art 61(8), where it can only mean the requesting authority.]

**Q131** Art 62(7). Words: "shall be presumed to be met and require an opinion or an urgent binding decision from the Board". Under Art 62(7), may the Board's response be an opinion alone? Expected: TRUE. Under Art 61(8), may it be an opinion alone? FALSE (61(8) says "an urgent binding decision").

---

## Article 63

**Q132** Art 63. Words: "the supervisory authorities shall cooperate with each other". Are the authorities under a duty to cooperate with each other through the consistency mechanism? Expected: TRUE.

**Q133** Art 63. Words: "and, where relevant, with the Commission". Cooperation with the Commission is relevant. Does the duty to cooperate with the Commission arise? Expected: TRUE.

**Q134** Art 63. Cooperation with the Commission is not relevant. Does the duty to cooperate with the Commission arise? Expected: FALSE ("where relevant").

---

## Article 64

**Q135** Art 64(1)(a). Words: "aims to adopt a list of the processing operations subject to the requirement for a data protection impact assessment pursuant to Article 35(4)". A competent authority intends to adopt such a list. Must the Board issue an opinion? Expected: TRUE.

**Q136** Art 64(1)(a). The list is the one under Article 35(5) (operations not requiring an assessment). Does Art 64(1)(a) require an opinion? Expected: NOTHING (limited by its own wording: "pursuant to Article 35(4)"; no "only").

**Q137** Art 64(1)(b). Words: "concerns a matter pursuant to Article 40(7) whether a draft code of conduct or an amendment or extension to a code of conduct complies with this Regulation". An amendment to a code of conduct. Opinion required? Expected: TRUE.

**Q138** Art 64(1)(c). Words: "aims to approve the requirements for accreditation of a body pursuant to Article 41(3)". Opinion required? Expected: TRUE. Words: "of a certification body pursuant to Article 43(3)". TRUE. Words: "the criteria for certification referred to in Article 42(5)". TRUE.

**Q139** Art 64(1)(d). Words: "aims to determine standard data protection clauses referred to in point (d) of Article 46(2) and in Article 28(8)". Opinion required? Expected: TRUE. Standard clauses referred to in point (c) of Article 46(2)? Expected: NOTHING (limited by its own wording).

**Q140** Art 64(1)(e). Words: "aims to authorise contractual clauses referred to in point (a) of Article 46(3)". Opinion required? Expected: TRUE. Clauses referred to in point (b) of Article 46(3)? Expected: NOTHING.

**Q141** Art 64(1)(f). Words: "aims to approve binding corporate rules within the meaning of Article 47". Opinion required? Expected: TRUE.

**Q142** Art 64(1). Words: "where a competent supervisory authority intends to adopt any of the measures below". The authority does not intend to adopt any listed measure. Must the Board issue an opinion under Art 64(1)? Expected: FALSE (condition fails).

**Q143** Art 64(1). A competent authority intends to approve the certification of one named controller (not among (a) to (f)). Opinion required under Art 64(1)? Expected: NOTHING (list not closed by "only").

**Q144** Art 64(1). Words: "To that end, the competent supervisory authority shall communicate the draft decision to the Board". The authority intends to approve binding corporate rules. Must it communicate the draft decision to the Board? Expected: TRUE.

**Q145** Art 64(2). Words: "Any supervisory authority, the Chair of the Board or the Commission may request that any matter of general application or producing effects in more than one Member State be examined by the Board". A supervisory authority requests examination of a matter of general application. Permitted? Expected: TRUE. The Chair? TRUE. The Commission? TRUE.

**Q146** Art 64(2). A controller requests that the Board examine a matter. Does Art 64(2) allow it? Expected: NOTHING (silent: the list names authorities, the Chair and the Commission, and does not say "only").

**Q147** Art 64(2). The matter is neither of general application nor producing effects in more than one Member State. Does Art 64(2) allow a request? Expected: NOTHING (limited by its own wording; no "only"). [FORK-ii]

**Q148** Art 64(2). Words: "in particular where a competent supervisory authority does not comply with the obligations for mutual assistance in accordance with Article 61". A matter producing effects in two Member States arises because a competent authority has not complied with Art 61. Does the request qualify? Expected: TRUE.

**Q149** Art 64(3). Words: "the Board shall issue an opinion on the matter submitted to it provided that it has not already issued an opinion on the same matter". The Board has not already issued an opinion on the matter. Must it issue one? Expected: TRUE.

**Q150** Art 64(3). The Board has already issued an opinion on the same matter. Must it issue another? Expected: FALSE ("provided that").

**Q151** Art 64(3). Words: "That opinion shall be adopted within eight weeks". Matter submitted on 1 March 2027 (taken as the start; the text does not name one). Last day without extension? Expected: 26 April 2027. [AMBIGUOUS: the text does not say from when the eight weeks run; I take the submission.]

**Q152** Art 64(3). Same, adopted on 26 April 2027, no extension. In time? Expected: TRUE. Adopted on 27 April 2027? Expected: FALSE (one day over).

**Q153** Art 64(3). Words: "That period may be extended by a further six weeks, taking into account the complexity of the subject matter." Extended. Last day? Expected: 7 June 2027 (eight plus six weeks, 98 days).

**Q154** Art 64(3). Extended; adopted on 7 June 2027. In time? Expected: TRUE. On 8 June 2027? FALSE.

**Q155** Art 64(3). The period is not extended; adopted on 10 May 2027 (day 70). In time? Expected: FALSE.

**Q156** Art 64(3). Words: "by simple majority of the members of the Board". Board of 30 members; 16 in favour. Adopted by simple majority? Expected: TRUE.

**Q157** Art 64(3). Board of 30 members; exactly 15 in favour. Simple majority? Expected: FALSE (exactly half is not a majority).

**Q158** Art 64(3). Board of 27 members; 14 in favour. Simple majority? Expected: TRUE. 13 in favour? Expected: FALSE.

**Q159** Art 64(3). Board of 30 members; 12 in favour, 3 against, 15 abstaining or absent. Simple majority "of the members"? Expected: FALSE.

**Q160** Art 64(3), last sentence. Words: "a member which has not objected within a reasonable period indicated by the Chair, shall be deemed to be in agreement with the draft decision". A member did not object within the period the Chair indicated, on a paragraph 1 draft decision. Deemed in agreement? Expected: TRUE.

**Q161** Art 64(3). The member objected within the period. Deemed in agreement? Expected: FALSE.

**Q162** Art 64(3). The member is silent and the Chair's period has not yet run out. Deemed in agreement? Expected: FALSE (not yet).

**Q163** Art 64(3). Words: "Regarding the draft decision referred to in paragraph 1". The silent member's matter is a paragraph 2 request (not a draft decision). Deemed in agreement? Expected: NOTHING (limited by its own wording).

**Q164** Art 64(3). The Chair indicated no period at all and the member is silent. Deemed in agreement? Expected: FALSE (the deeming runs from "a reasonable period indicated by the Chair"; with none indicated the condition is not met). [AMBIGUOUS]

**Q165** Art 64(4). Words: "shall, without undue delay, communicate by electronic means to the Board, using a standardised format any relevant information". A supervisory authority communicated the information electronically in a standardised format. Duty met? Expected: TRUE.

**Q166** Art 64(4). Words: "including as the case may be a summary of the facts, the draft decision, the grounds which make the enactment of such measure necessary, and the views of other supervisory authorities concerned". A draft decision exists. Must it be among the information communicated? Expected: TRUE. Other relevant information (not on that list)? Expected: TRUE too ("any relevant information, including"); the list is not closed.

**Q167** Art 64(4). The information is sent by post. Duty met? Expected: FALSE.

**Q168** Art 64(5). Words: "The Chair of the Board shall, without undue, delay inform by electronic means: (a) the members of the Board and the Commission of any relevant information". The Chair informs the members and the Commission electronically. Expected: FULFILLED; informs only the members: still owed.

**Q169** Art 64(5)(b). Words: "the supervisory authority referred to, as the case may be, in paragraphs 1 and 2, and the Commission of the opinion and make it public". Must the Chair make the opinion public? Expected: TRUE.

**Q170** Art 64(5)(a). Words: "The secretariat of the Board shall, where necessary, provide translations of relevant information". Translations are necessary. Does the duty arise? Expected: TRUE. Not necessary? Expected: FALSE.

**Q171** Art 64(6). Words: "shall not adopt its draft decision referred to in paragraph 1 within the period referred to in paragraph 3". The Board's eight-week period (no extension) runs from 1 March 2027; the authority adopts its draft decision on 26 April 2027. Barred? Expected: TRUE.

**Q172** Art 64(6). Same, adopted on 27 April 2027, no extension. Barred by Art 64(6)? Expected: FALSE.

**Q173** Art 64(6). The period was extended (to 7 June 2027); the authority adopts on 20 May 2027. Barred? Expected: TRUE.

**Q174** Art 64(6). The Board issued its opinion on day 20, well before day 56. The authority adopts on day 30. Barred? Expected: TRUE. [AMBIGUOUS: the text says "within the period referred to in paragraph 3", which is the eight weeks, not the time until the opinion; I read it literally. The other reading ends the bar when the opinion is issued.]

**Q175** Art 64(6). The authority adopts a decision on a matter that came only by a paragraph 2 request. Barred by Art 64(6)? Expected: NOTHING (limited by its own wording: "referred to in paragraph 1").

**Q176** Art 64(7). Words: "shall, within two weeks after receiving the opinion, communicate to the Chair of the Board by electronic means whether it will maintain or amend its draft decision". Opinion received 1 March 2027. Last day? Expected: 15 March 2027.

**Q177** Art 64(7). Same, communicated electronically in a standardised format on 15 March 2027. Outcome? Expected: FULFILLED.

**Q178** Art 64(7). Same, communicated on 16 March 2027. Outcome? Expected: BREACH.

**Q179** Art 64(7). Words: "and, if any, the amended draft decision, using a standardised format". The authority amends but sends no amended draft. Duty met? Expected: FALSE. It maintains and sends none? Expected: TRUE (nothing to send).

**Q180** Art 64(7). Communicated on paper within the two weeks. Duty met? Expected: FALSE ("by electronic means, ... using a standardised format").

**Q181** Art 64(8). Words: "Where the competent supervisory authority referred to in paragraph 1 informs the Chair of the Board within the period referred to in paragraph 7 of this Article that it does not intend to follow the opinion of the Board, in whole or in part, providing the relevant grounds, Article 65(1) shall apply." It informs the Chair on day 14 that it will not follow the opinion in part, with grounds. Does Art 65(1) apply under 64(8)? Expected: TRUE.

**Q182** Art 64(8). It informs the Chair on day 15 (late), with grounds. Does Art 64(8) apply Art 65(1)? Expected: FALSE.

**Q183** Art 64(8). It informs the Chair on day 10 that it will not follow the opinion but gives no grounds. Does Art 64(8) apply? Expected: FALSE ("providing the relevant grounds").

---

## Article 65

**Q184** Art 65(1)(a). Words: "where, in a case referred to in Article 60(4), a supervisory authority concerned has raised a relevant and reasoned objection to a draft decision of the lead supervisory authority and the lead supervisory authority has not followed the objection or has rejected such an objection as being not relevant or reasoned". An in-time objection, not followed. Must the Board adopt a binding decision? Expected: TRUE.

**Q185** Art 65(1)(a). The lead authority followed the objection. Must the Board adopt a binding decision under (a)? Expected: FALSE.

**Q186** Art 65(1)(a). The lead authority rejected the objection as not relevant. Must the Board decide? Expected: TRUE.

**Q187** Art 65(1)(a). The objection was raised outside the Art 60(4) period (not "a case referred to in Article 60(4)"). Must the Board decide under (a)? Expected: FALSE ("where, in a case referred to in Article 60(4)" fails).

**Q188** Art 65(1)(a). Words: "The binding decision shall concern all the matters which are the subject of the relevant and reasoned objection, in particular whether there is an infringement of this Regulation". Does the binding decision cover matters raised in the objection other than infringement? Expected: TRUE. Matters not raised in the objection? Expected: NOTHING (limited by its own wording; no "only").

**Q189** Art 65(1)(b). Words: "where there are conflicting views on which of the supervisory authorities concerned is competent for the main establishment". There are conflicting views. Must the Board decide? Expected: TRUE.

**Q190** Art 65(1)(b). There are no conflicting views. Must the Board decide under (b)? Expected: FALSE.

**Q191** Art 65(1)(c). Words: "where a competent supervisory authority does not request the opinion of the Board in the cases referred to in Article 64(1)". A competent authority intends to approve binding corporate rules and does not request the opinion. Must the Board decide? Expected: TRUE.

**Q192** Art 65(1)(c). Words: "or does not follow the opinion of the Board issued under Article 64". The authority does not follow the opinion. Must the Board decide? Expected: TRUE.

**Q193** Art 65(1)(c). A competent authority does not request an opinion on a matter that is not one of the Art 64(1) cases. Does (c) apply? Expected: FALSE ("in the cases referred to in Article 64(1)" fails).

**Q194** Art 65(1)(c). Words: "any supervisory authority concerned or the Commission may communicate the matter to the Board". May an authority concerned communicate it? TRUE. The Commission? TRUE. A controller? Expected: NOTHING (silent).

**Q195** Art 65(1). A situation matches none of (a), (b) or (c). Must the Board adopt a binding decision under Art 65(1)? Expected: NOTHING (list not closed: "in the following cases", no "only").

**Q196** Art 65(2). Words: "shall be adopted within one month from the referral of the subject-matter". Referral on 10 March 2027, no extension. Last day? Expected: 10 April 2027.

**Q197** Art 65(2). Words: "That period may be extended by a further month on account of the complexity of the subject-matter." Extended. Last day? Expected: 10 May 2027.

**Q198** Art 65(2). Words: "by a two-thirds majority of the members of the Board". Board of 30; 20 in favour. Two-thirds majority? Expected: TRUE (exactly two thirds). 19 in favour? Expected: FALSE.

**Q199** Art 65(2). Board of 28 members; 19 in favour (2/3 of 28 is 18.67). Two-thirds? Expected: TRUE. 18 in favour (64.3%)? Expected: FALSE.

**Q200** Art 65(2). Board of 27 members; 18 in favour (exactly two thirds). Expected: TRUE. 17? FALSE.

**Q201** Art 65(2), last sentence. Words: "shall be reasoned and addressed to the lead supervisory authority and all the supervisory authorities concerned and binding on them". Is the decision binding on the lead authority? TRUE. Is it addressed to every authority concerned? TRUE.

**Q202** Art 65(2). Is the Board's decision addressed to the controller? Expected: NOTHING (silent: the controller is not among those named, and the text does not say "only").

**Q203** Art 65(3). Words: "it shall adopt its decision within two weeks following the expiration of the second month referred to in paragraph 2 by a simple majority". Referral on 10 March 2027. Last day for the fallback decision? Expected: 24 May 2027. [AMBIGUOUS: the fallback is anchored to "the second month"; I read it as running only after two months from referral whether or not an extension was formally recorded.]

**Q204** Art 65(3). Same, decision on 24 May 2027. In time? TRUE. On 25 May 2027? FALSE.

**Q205** Art 65(3). Board of 30; in the fallback window, 16 in favour. Adopted? Expected: TRUE (simple majority is enough here, two thirds is not required).

**Q206** Art 65(3). Board of 30; 15 in favour and 15 against. Words: "Where the members of the Board are split, the decision shall by adopted by the vote of its Chair." Whose vote decides? Expected: the Chair's.

**Q207** Art 65(3). In the first period (within the first two months), 16 of 30 in favour. Adopted under Art 65(2)? Expected: FALSE (two thirds needed before the fallback).

**Q208** Art 65(4). Words: "The supervisory authorities concerned shall not adopt a decision on the subject matter submitted to the Board under paragraph 1 during the periods referred to in paragraphs 2 and 3." Referral 10 March 2027, extended; an authority concerned adopts a decision on 20 April 2027. Barred? Expected: TRUE.

**Q209** Art 65(4). Same, adopts on 25 May 2027 (after the fallback window). Barred by Art 65(4)? Expected: FALSE.

**Q210** Art 65(4). Same, adopts on 24 May 2027. Barred? Expected: TRUE.

**Q211** Art 65(5). Words: "The Chair of the Board shall notify, without undue delay, the decision referred to in paragraph 1 to the supervisory authorities concerned. It shall inform the Commission thereof." The Chair notified the authorities and informed the Commission. Expected: FULFILLED; notified the authorities only: still owed.

**Q212** Art 65(5). Words: "The decision shall be published on the website of the Board without delay after the supervisory authority has notified the final decision referred to in paragraph 6." The final decision has not yet been notified. Is publication yet due? Expected: FALSE (not yet due).

**Q213** Art 65(6). Words: "shall adopt its final decision on the basis of the decision referred to in paragraph 1 of this Article, without undue delay and at the latest by one month after the Board has notified its decision". Board notified on 10 March 2027. Last day for the final decision? Expected: 10 April 2027. Adopted on 10 April: FULFILLED. On 11 April: BREACH.

**Q214** Art 65(6). Words: "shall inform the Board of the date when its final decision is notified respectively to the controller or the processor and to the data subject". The authority informed the Board of both dates. Expected: FULFILLED; informed of one: still owed.

**Q215** Art 65(6). Words: "The final decision shall refer to the decision referred to in paragraph 1", "shall specify that the decision referred to in that paragraph will be published on the website of the Board", "The final decision shall attach the decision". A final decision refers to, specifies publication of, and attaches the Board's decision. Compliant? Expected: TRUE. It lacks the attachment? Expected: FALSE. It does not mention publication? Expected: FALSE.

**Q216** Art 65(6). Words: "The final decision of the supervisory authorities concerned shall be adopted under the terms of Article 60(7), (8) and (9)." A complaint was wholly dismissed. Which authority adopts the final decision? Expected: the authority with which the complaint was lodged.

**Q217** Art 65(6). The Board's decision concerns a complaint acted on in full. Which authority adopts the final decision? Expected: the lead authority (under Art 60(7)).

---

## Article 66

**Q218** Art 66(1). Words: "In exceptional circumstances, where a supervisory authority concerned considers that there is an urgent need to act in order to protect the rights and freedoms of data subjects, it may ... immediately adopt provisional measures". Exceptional circumstances; an authority concerned considers there is an urgent need. May it adopt provisional measures? Expected: TRUE.

**Q219** Art 66(1). No exceptional circumstances. May it adopt provisional measures under Art 66(1)? Expected: FALSE. [FORK-ii]

**Q220** Art 66(1). The authority concerned does not consider there is an urgent need. May it? Expected: FALSE. [FORK-ii]

**Q221** Art 66(1). Words: "by way of derogation from the consistency mechanism referred to in Articles 63, 64 and 65 or the procedure referred to in Article 60". May the authority adopt the measures without first going through Art 64 and Art 60? Expected: TRUE.

**Q222** Art 66(1). Words: "intended to produce legal effects on its own territory". The measure is to take effect on another Member State's territory. May it be adopted under Art 66(1)? Expected: NOTHING (limited by its own wording).

**Q223** Art 66(1). Words: "a supervisory authority concerned". An authority that is not an authority concerned wants to adopt a provisional measure under Art 66(1). May it? Expected: NOTHING (limited by its own wording; Art 66(3) is a separate route).

**Q224** Art 66(1). Words: "with a specified period of validity which shall not exceed three months". Provisional measure adopted 10 March 2027, valid until 10 June 2027. Within the limit? Expected: TRUE.

**Q225** Art 66(1). Valid until 11 June 2027. Within the limit? Expected: FALSE ("shall not exceed three months").

**Q226** Art 66(1). The measure has no specified period of validity. Is it within what Art 66(1) grants? Expected: NOTHING (limited by its own wording: the grant is of measures "with a specified period of validity"). [FORK-ii]

**Q227** Art 66(1), second sentence. Words: "shall, without delay, communicate those measures and the reasons for adopting them to the other supervisory authorities concerned, to the Board and to the Commission". Communicated to all three. Expected: FULFILLED. Communicated to the authorities concerned and the Board but not the Commission: still owed.

**Q228** Art 66(1). Reasons were communicated with the measures. Compliant? Expected: TRUE. Measures communicated without reasons: FALSE (not met).

**Q229** Art 66(2). Words: "Where a supervisory authority has taken a measure pursuant to paragraph 1 and considers that final measures need urgently be adopted, it may request an urgent opinion or an urgent binding decision from the Board, giving reasons". It has taken a paragraph 1 measure and considers final measures urgent; it gives reasons. May it request? Expected: TRUE.

**Q230** Art 66(2). It has not taken a paragraph 1 measure. May it request under Art 66(2)? Expected: FALSE. [FORK-ii]

**Q231** Art 66(2). It has taken a paragraph 1 measure, considers final measures urgent, but gives no reasons. Is the request within what Art 66(2) grants? Expected: FALSE (the text grants a request "giving reasons"). [FORK-ii]

**Q232** Art 66(3). Words: "Any supervisory authority may request an urgent opinion or an urgent binding decision, as the case may be, from the Board where a competent supervisory authority has not taken an appropriate measure in a situation where there is an urgent need to act". An authority that is not concerned requests, giving reasons. Permitted? Expected: TRUE.

**Q233** Art 66(3). The competent authority has taken an appropriate measure. May another authority request under Art 66(3)? Expected: FALSE.

**Q234** Art 66(3). There is no urgent need to act. May it request? Expected: FALSE.

**Q235** Art 66(3). Words: "giving reasons for requesting such opinion or decision, including for the urgent need to act". The request gives reasons for the request but none for the urgent need. Does it meet Art 66(3)? Expected: FALSE.

**Q236** Art 66(4). Words: "shall be adopted within two weeks by simple majority of the members of the Board". Request made 1 March 2027 (taken as the start; the text names none). Last day? Expected: 15 March 2027. [AMBIGUOUS]

**Q237** Art 66(4). Same, adopted 15 March 2027. In time? TRUE. 16 March 2027? FALSE.

**Q238** Art 66(4). Words: "By derogation from Article 64(3) and Article 65(2)". An urgent binding decision; Board of 30; 16 in favour. Adopted? Expected: TRUE (a simple majority suffices; the two-thirds rule of Art 65(2) does not apply).

**Q239** Art 66(4). Board of 30; 15 in favour. Adopted? Expected: FALSE.

**Q240** Art 66(4). May the urgent opinion period be extended by six weeks as in Art 64(3)? Expected: NOTHING (silent: the paragraph derogates from Art 64(3) and states "within two weeks", and names no extension). [AMBIGUOUS]

---

## Article 67

**Q241** Art 67. Words: "The Commission may adopt implementing acts of general scope in order to specify the arrangements for the exchange of information by electronic means between supervisory authorities, and between supervisory authorities and the Board". May the Commission adopt such acts for exchanges between authorities and the Board? Expected: TRUE.

**Q242** Art 67. Exchange of information between a supervisory authority and a controller. Does Art 67 grant the Commission this power? Expected: NOTHING (limited by its own wording).

**Q243** Art 67. Words: "in particular the standardised format referred to in Article 64". An act specifying the standardised format of Art 64. Within the grant? Expected: TRUE. An act specifying another exchange arrangement between authorities? Expected: TRUE ("in particular" does not narrow).

**Q244** Art 67. Words: "Those implementing acts shall be adopted in accordance with the examination procedure referred to in Article 93(2)." An act adopted by the examination procedure. Compliant? TRUE. By another procedure? FALSE.

---

## Seat questions (what the provisions mean to a person; there is no seat for an authority)

### Data subject

**Q245** Art 60(7). Words: "The supervisory authority with which a complaint has been lodged shall inform the complainant on the decision." As a data subject who lodged a complaint and whose complaint led to a decision on the controller, will the authority I complained to inform me of the decision? Expected: TRUE.

**Q246** Art 60(7). As a data subject who lodged no complaint, may I demand to be informed of the decision under Art 60(7)? Expected: NOTHING (silent: the duty is to "the complainant"; no "only").

**Q247** Art 60(8). Words: "where a complaint is dismissed or rejected, the supervisory authority with which the complaint was lodged shall adopt the decision and notify it to the complainant". As a complainant whose complaint is dismissed, is the decision adopted and notified to me by the authority I complained to? Expected: TRUE. By the lead authority? Expected: FALSE.

**Q248** Art 60(9). As a complainant whose complaint is partly dismissed, partly acted on, by agreement: how many separate decisions will there be? Expected: 2. Who informs me of the controller part? Expected: the lead authority ("shall inform the complainant thereof"). Who adopts the dismissal part and notifies me? Expected: my own authority.

**Q249** Art 60 and the right to complain. As a data subject, does Art 60 give me the right to lodge a complaint? Expected: NOTHING (points outside the text: the right to lodge is not stated in Articles 60 to 67).

**Q250** Art 65(6). Words: "shall inform the Board of the date when its final decision is notified respectively to the controller or the processor and to the data subject". As a complainant, will the final decision be notified to me? Expected: TRUE (where the complaint was lodged with that authority). As a data subject who did not complain? Expected: NOTHING.

**Q251** Art 65(5). As a data subject, will the Board's binding decision be published on the Board's website? Expected: TRUE (after the final decision is notified).

**Q252** Art 65(6). As a data subject, will the final decision I receive attach the Board's decision? Expected: TRUE.

**Q253** Art 64(5)(b). As a data subject, will the Board's opinion be made public? Expected: TRUE.

**Q254** Art 64(2). As a data subject, may I request that the Board examine a matter? Expected: NOTHING (silent).

**Q255** Art 66(3). As a data subject, may I request an urgent opinion from the Board? Expected: NOTHING (silent: "Any supervisory authority"; no "only").

**Q256** Art 66(1). As a data subject, where an authority concerned considers there is an urgent need to protect my rights and freedoms and exceptional circumstances exist, may it adopt measures affecting me for three months? Expected: TRUE. For four months? Expected: FALSE.

**Q257** Art 60(11). As a data subject, where exceptional circumstances exist and an authority concerned has reasons to consider an urgent need to protect data subjects' interests, does the urgency procedure apply? Expected: TRUE.

**Q258** Art 61(3). As a data subject, may an authority that received information about me through mutual assistance use it for a purpose other than the one for which it was requested? Expected: FALSE.

**Q259** Art 61(7). As a data subject, may the requested authority charge me a fee for action taken on a mutual assistance request? Expected: FALSE ("shall not charge a fee for any action"; the text does not name who may not be charged).

**Q260** Art 62(2). As a data subject in a Member State where, with data subjects in another Member State, a significant number are likely to be substantially affected, does my Member State's authority have the right to participate in joint operations? Expected: TRUE. Where only data subjects in my Member State are affected? Expected: FALSE.

**Q261** Art 62(5). As a data subject harmed in a Member State by seconded staff from another Member State, who makes good the damage? Expected: the Member State in whose territory the damage was caused. Can I claim against the seconding Member State directly under Art 62? Expected: NOTHING (silent; the seconding State reimburses the other State).

### Controller

**Q262** Art 60(7). As a controller, will the lead authority's decision be notified to my main establishment or single establishment? Expected: TRUE.

**Q263** Art 60(7). As a controller, is the lead authority the authority that adopts a decision acting on a complaint against me? Expected: TRUE. Is it the lead authority where the complaint is dismissed? Expected: FALSE (Art 60(8): the complainant's authority).

**Q264** Art 60(8). As a controller, where a complaint against me is dismissed, will the complainant's authority inform me? Expected: TRUE.

**Q265** Art 60(9). As a controller, where a complaint is partly acted on and partly dismissed, will the part concerning actions in relation to me be notified to my main establishment or single establishment on the territory of the lead authority's Member State? Expected: TRUE.

**Q266** Art 60(10). As a controller notified of the lead authority's decision under paragraph 7, must I take the necessary measures for all my establishments in the Union? Expected: TRUE. If I am not yet notified? Expected: FALSE. For an establishment outside the Union? Expected: NOTHING.

**Q267** Art 60(10). As a controller, must I notify the measures I take to the lead authority? Expected: TRUE. To another authority? Expected: still owed to the lead authority.

**Q268** Art 60(10). As a controller notified on 1 March 2027, is there a date by which I must have taken the measures? Expected: NOTHING (silent: no deadline).

**Q269** Art 60(6). As a controller, once no authority concerned has objected within the period, is the draft decision binding on the lead authority? Expected: TRUE.

**Q270** Art 64(1)(f). As a controller who has applied for approval of binding corporate rules, will the Board issue an opinion before they are approved? Expected: TRUE (the Board shall issue an opinion where the competent authority intends to approve them).

**Q271** Art 64(6) and (3). As a controller awaiting the competent authority's decision on my binding corporate rules, referred to the Board on 1 March 2027 and not extended: may the authority approve them on 26 April 2027? Expected: FALSE (barred). On 27 April 2027? Expected: FALSE as to the Art 64(6) bar (not barred), though nothing says the authority must act then.

**Q272** Art 64(3). As a controller whose standard-clause request was referred on 1 March 2027, what is the latest date by which the Board must adopt its opinion, without and with extension? Expected: 26 April 2027, and with extension 7 June 2027.

**Q273** Art 64(1)(e). As a controller seeking authorisation of contractual clauses referred to in point (a) of Article 46(3), will the Board issue an opinion? Expected: TRUE. Administrative arrangements under point (b) of Art 46(3)? Expected: NOTHING.

**Q274** Art 64(2). As a controller, may I ask the Board to examine a matter? Expected: NOTHING (silent).

**Q275** Art 65(6). As a controller, will the final decision notified to me attach the Board's decision and say it will be published? Expected: TRUE.

**Q276** Art 65(2). As a controller, is the Board's binding decision addressed to me? Expected: NOTHING (silent: addressed to the lead authority and the authorities concerned). Is it binding on me? Expected: NOTHING (silent as to controllers: "binding on them").

**Q277** Art 66(1). As a controller, may an authority concerned adopt a provisional measure affecting me without first following the Art 60 procedure, where exceptional circumstances exist and it considers there is an urgent need? Expected: TRUE. Valid for four months? Expected: FALSE.

**Q278** Art 62(3). As a controller, may seconded staff of another Member State's authority exercise investigative powers on my premises without host-authority staff present? Expected: FALSE ("only under the guidance and in the presence").

**Q279** Art 62(4). As a controller, who is responsible for damage that seconded staff cause me during a joint operation in my Member State? Expected: the Member State of the host authority.

**Q280** Art 61(3). As a controller, may an authority use information about me that it received through mutual assistance for another purpose? Expected: FALSE.

**Q281** Art 60(7): As a controller, does Art 60 say which authority is my lead authority? Expected: NOTHING (points outside the text: Art 56).

### Processor

**Q282** Art 60(7). As a processor, will the lead authority's decision be notified to my main establishment or single establishment? Expected: TRUE ("of the controller or processor").

**Q283** Art 60(10). As a processor notified of the lead authority's decision under paragraph 7 or 9, must I take the necessary measures for all my establishments in the Union? Expected: TRUE. Must I notify the measures to the lead authority? Expected: TRUE.

**Q284** Art 60(8). As a processor, where a complaint against the controller is dismissed, will the complainant's authority inform me? Expected: NOTHING (the text says "the controller").

**Q285** Art 60(9). As a processor, where the dismissal part is adopted by the complainant's authority, will it inform me? Expected: TRUE ("the controller or processor").

**Q286** Art 65(6). As a processor, will the final decision be notified to me? Expected: TRUE ("the controller or the processor").

**Q287** Art 62(2). As a processor with establishments in three Member States, does the authority of each have the right to participate in joint operations? Expected: TRUE.

**Q288** Art 60(2). As a processor established in another Member State, may the lead authority conduct joint operations for monitoring the implementation of a measure concerning me? Expected: TRUE.

**Q289** Art 64(2). As a processor, may I request that the Board examine a matter? Expected: NOTHING.

**Q290** Art 65(2). As a processor, is the Board's binding decision addressed to me? Expected: NOTHING.

**Q291** Art 61(7). As a processor, may a requested authority charge me a fee for action taken on a mutual assistance request? Expected: FALSE.

**Q292** Art 62(3). As a processor, may seconded staff exercise investigative powers on my premises without host-authority staff present? Expected: FALSE.

**Q293** Art 66(1). As a processor, may an authority concerned adopt a provisional measure valid for three months that affects me, in exceptional circumstances with urgent need? Expected: TRUE; for four months FALSE.

**Q294** Art 60(10). As a processor, do the measures I must take cover my establishments outside the Union? Expected: NOTHING.
