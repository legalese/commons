#### `P9-art-77`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 77(1) the data subject has the right to lodge a complaint with a supervisory authority` | MAYBE BOOLEAN | the person is the data subject (BOOLEAN); the data subject considers that the processing of personal data relating to him or her infringes this Regulation (BOOLEAN); where the complaint is lodged (Art 77(1) where the complaint is lodged) |
| fn | `Art 77(1) the right to lodge a complaint leaves any other administrative or judicial remedy unaffected` | MAYBE BOOLEAN | the data subject has another administrative or judicial remedy (BOOLEAN) |
| fn | `Art 77(2) the supervisory authority informs the complainant on the progress and the outcome of the complaint including the possibility of a judicial remedy pursuant to Article 78` | MAYBE Duty outcome | the supervisory authority is the one with which the complaint has been lodged (BOOLEAN); the authority has informed the complainant on the progress of the complaint (BOOLEAN); the authority has informed the complainant on the outcome of the complaint (BOOLEAN); the information includes the possibility of a judicial remedy pursuant to Article 78 (BOOLEAN) |
| rule | `Art 77(2) the supervisory authority must inform the complainant on the progress and the outcome of the complaint including the possibility of a judicial remedy pursuant to Article 78` | DEONTIC Role in the Regulation Art 77(2) action | the supervisory authority is the one with which the complaint has been lodged (BOOLEAN) |

#### `P9-art-78`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 78(1) the person has the right to an effective judicial remedy against a legally binding decision of a supervisory authority concerning them` | MAYBE BOOLEAN | person (Kind of person or body); the decision is a decision of a supervisory authority (BOOLEAN); the decision is legally binding (BOOLEAN); the decision concerns the person (BOOLEAN) |
| fn | `Art 78(1) and (2) the right to an effective judicial remedy leaves any other administrative or non-judicial remedy unaffected` | MAYBE BOOLEAN | the person has another administrative or non-judicial remedy (BOOLEAN) |
| fn | `Art 78(2) the supervisory authority does not inform the data subject within three months on the progress or outcome of the complaint` | BOOLEAN | the date the complaint was lodged (DATE); the supervisory authority has informed the data subject on the progress or outcome of the complaint (BOOLEAN); the date the supervisory authority informed the data subject (DATE); the date on which the question is asked (DATE) |
| fn | `Art 78(2) the data subject has the right to an effective judicial remedy where the competent supervisory authority does not handle the complaint or does not inform within three months` | MAYBE BOOLEAN | the person is the data subject (BOOLEAN); a complaint has been lodged pursuant to Article 77 (BOOLEAN); the supervisory authority is competent pursuant to Articles 55 and 56 (BOOLEAN); the supervisory authority does not handle the complaint (BOOLEAN); the date the complaint was lodged (DATE); the supervisory authority has informed the data subject on the progress or outcome of the complaint (BOOLEAN); the date the supervisory authority informed the data subject (DATE); the date on which the question is asked (DATE) |
| fn | `Art 78(3) the court is one before which proceedings against a supervisory authority are to be brought` | MAYBE BOOLEAN | the proceedings are against a supervisory authority (BOOLEAN); the court is a court of the Member State where the supervisory authority is established (BOOLEAN) |
| fn | `Art 78(4) the supervisory authority forwards the opinion or decision of the Board to the court` | MAYBE Duty outcome | proceedings are brought against a decision of a supervisory authority (BOOLEAN); the decision was preceded by an opinion or a decision of the Board in the consistency mechanism (BOOLEAN); the supervisory authority has forwarded that opinion or decision to the court (BOOLEAN) |
| rule | `Art 78(4) the supervisory authority must forward the opinion or decision of the Board to the court` | DEONTIC Role in the Regulation Art 78(4) action | proceedings are brought against a decision of a supervisory authority (BOOLEAN); the decision was preceded by an opinion or a decision of the Board in the consistency mechanism (BOOLEAN) |

#### `P9-art-79`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 79(1) the data subject has the right to an effective judicial remedy where he or she considers that his or her rights have been infringed` | MAYBE BOOLEAN | the person is the data subject (BOOLEAN); the data subject considers that his or her rights under this Regulation have been infringed as a result of the processing of his or her personal data in non-compliance with this Regulation (BOOLEAN) |
| fn | `Art 79(1) the right to an effective judicial remedy leaves any available administrative or non-judicial remedy, including the right to lodge a complaint pursuant to Article 77, unaffected` | MAYBE BOOLEAN | the data subject has an available administrative or non-judicial remedy (BOOLEAN) |
| fn | `Art 79(2) the court is one before which proceedings against a controller or a processor may be brought` | MAYBE BOOLEAN | the proceedings are against a controller or a processor (BOOLEAN); the court is a court of the Member State where the controller or processor has an establishment (BOOLEAN); the court is a court of the Member State where the data subject has his or her habitual residence (BOOLEAN); the controller or processor is a public authority of a Member State acting in the exercise of its public powers (BOOLEAN) |

#### `P9-art-80`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 80(1) the body is one that the data subject has the right to mandate` | MAYBE BOOLEAN | the body is a not-for-profit body, organisation or association (BOOLEAN); the body has been properly constituted in accordance with the law of a Member State (BOOLEAN); the body has statutory objectives which are in the public interest (BOOLEAN); the body is active in the field of the protection of data subjects' rights and freedoms with regard to the protection of their personal data (BOOLEAN) |
| fn | `Art 80(1) the data subject has the right to mandate the body to act on his or her behalf` | MAYBE BOOLEAN | the person is the data subject (BOOLEAN); the body is one that the data subject has the right to mandate (MAYBE BOOLEAN); what the body is mandated to do (Art 80(1) what the body is mandated to do); Member State law provides for the body to exercise the right to receive compensation on the data subject's behalf (BOOLEAN) |
| fn | `Art 80(2) the body has the right, independently of a data subject's mandate, to lodge a complaint and to exercise the rights referred to in Articles 78 and 79` | MAYBE BOOLEAN | the body is one that the data subject has the right to mandate (MAYBE BOOLEAN); the Member State has provided that the body has that right independently of a data subject's mandate (BOOLEAN); what the body does independently of a data subject's mandate (Art 80(2) what the body does independently of a data subject's mandate); the complaint is lodged in that Member State (BOOLEAN); the body considers that the rights of a data subject under this Regulation have been infringed as a result of the processing (BOOLEAN) |

#### `P9-art-81`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 81(1) the competent court contacts the court in the other Member State to confirm the existence of the proceedings` | MAYBE Duty outcome | a competent court of a Member State has information on proceedings (BOOLEAN); the proceedings concern the same subject matter as regards processing by the same controller or processor (BOOLEAN); the proceedings are pending in a court in another Member State (BOOLEAN); the court has contacted that court in the other Member State to confirm the existence of such proceedings (BOOLEAN) |
| rule | `Art 81(1) the competent court must contact the court in the other Member State to confirm the existence of the proceedings` | DEONTIC Art 81 party Art 81 action | a competent court of a Member State has information on proceedings (BOOLEAN); the proceedings concern the same subject matter as regards processing by the same controller or processor (BOOLEAN); the proceedings are pending in a court in another Member State (BOOLEAN) |
| fn | `Art 81(2) the court other than the court first seized may suspend its proceedings` | MAYBE BOOLEAN | proceedings concerning the same subject matter as regards processing of the same controller or processor are pending in a court in another Member State (BOOLEAN); the court is competent (BOOLEAN); the court is the court first seized (BOOLEAN) |
| rule | `Art 81(2) the court other than the court first seized may suspend its proceedings, as a regulative rule` | DEONTIC Art 81 party Art 81 action | proceedings concerning the same subject matter as regards processing of the same controller or processor are pending in a court in another Member State (BOOLEAN); the court is competent (BOOLEAN); the court is the court first seized (BOOLEAN) |
| fn | `Art 81(3) the court other than the court first seized may decline jurisdiction` | MAYBE BOOLEAN | the proceedings referred to in paragraph 2 are pending at first instance (BOOLEAN); one of the parties has applied (BOOLEAN); the court is the court first seized (BOOLEAN); the court first seized has jurisdiction over the actions in question (BOOLEAN); the law of the court first seized permits the consolidation of the actions (BOOLEAN) |
| rule | `Art 81(3) the court other than the court first seized may decline jurisdiction, as a regulative rule` | DEONTIC Art 81 party Art 81 action | the proceedings referred to in paragraph 2 are pending at first instance (BOOLEAN); one of the parties has applied (BOOLEAN); the court is the court first seized (BOOLEAN); the court first seized has jurisdiction over the actions in question (BOOLEAN); the law of the court first seized permits the consolidation of the actions (BOOLEAN) |

#### `P9-art-82`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 82(1) the person has the right to receive compensation from the controller or processor for the damage suffered` | MAYBE BOOLEAN | the person has suffered material damage (BOOLEAN); the person has suffered non-material damage (BOOLEAN); the damage is a result of an infringement of this Regulation (BOOLEAN) |
| fn | `Art 82(2) the controller involved in processing is liable for the damage caused by processing which infringes this Regulation` | MAYBE BOOLEAN | the body is a controller involved in the processing (BOOLEAN); the damage is caused by the processing (BOOLEAN); the processing infringes this Regulation (BOOLEAN) |
| fn | `Art 82(2) the processor is liable for the damage caused by processing` | MAYBE BOOLEAN | the body is a processor (BOOLEAN); the damage is caused by the processing (BOOLEAN); the processor has not complied with obligations of this Regulation specifically directed to processors (BOOLEAN); the processor has acted outside or contrary to lawful instructions of the controller (BOOLEAN) |
| fn | `Art 82(3) the controller or processor is exempt from liability under paragraph 2` | MAYBE BOOLEAN | the body proves that it is not in any way responsible for the event giving rise to the damage (BOOLEAN) |
| fn | `Art 82(2) and (3) the controller or processor is liable under paragraph 2 and is not exempt under paragraph 3` | MAYBE BOOLEAN | the answer of the sentence of paragraph 2 that applies to the body (MAYBE BOOLEAN); the answer of paragraph 3 (MAYBE BOOLEAN) |
| fn | `Art 82(4) each controller or processor is held liable for the entire damage` | MAYBE BOOLEAN | the number of controllers and processors involved in the same processing (NUMBER); the body is, under paragraphs 2 and 3, responsible for the damage caused by processing (MAYBE BOOLEAN) |
| fn | `Art 82(5) the body is entitled to claim back from the other controller or processor` | MAYBE BOOLEAN | the body has paid full compensation for the damage suffered (BOOLEAN); the payment was made in accordance with paragraph 4 (BOOLEAN); the other body is involved in the same processing (BOOLEAN); the other body is liable under the conditions set out in paragraph 2 (MAYBE BOOLEAN) |
| fn | `Art 82(5) the part of the compensation that the body is entitled to claim back from the other body` | MAYBE NUMBER | the paying body is entitled to claim back (MAYBE BOOLEAN); the compensation paid (NUMBER); the other body's part of responsibility for the damage, as a fraction of the whole (NUMBER) |
| fn | `Art 82(6) the court is one before which proceedings for exercising the right to receive compensation are to be brought` | MAYBE BOOLEAN | the proceedings are for exercising the right to receive compensation (BOOLEAN); the court is one before which proceedings against a controller or a processor may be brought, by Article 79(2) (MAYBE BOOLEAN); the court is competent under the law of the Member State referred to in Article 79(2) (BOOLEAN) |
| rule | `Art 82(1) the controller or processor must compensate the person for the damage suffered` | DEONTIC Role in the Regulation Art 82 action | body (Role in the Regulation); the body is liable under paragraph 2 and is not exempt under paragraph 3 (MAYBE BOOLEAN) |
| rule | `Art 82(5) the body may claim back from the other controller or processor that part of the compensation corresponding to their part of responsibility` | DEONTIC Role in the Regulation Art 82 action | body (Role in the Regulation); the body is entitled to claim back from the other controller or processor (MAYBE BOOLEAN) |

#### `P9-art-83`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 83(1) the imposition of the administrative fine in the individual case is effective, proportionate and dissuasive` | MAYBE Duty outcome | the fine is imposed pursuant to Article 83 in respect of an infringement referred to in paragraphs 4, 5 and 6 (BOOLEAN); the imposition of the fine in the individual case is effective (BOOLEAN); the imposition of the fine in the individual case is proportionate (BOOLEAN); the imposition of the fine in the individual case is dissuasive (BOOLEAN) |
| rule | `Art 83(1) the supervisory authority must ensure that the imposition of administrative fines is effective, proportionate and dissuasive` | DEONTIC Role in the Regulation Art 83(1) and (2) action | the fine is imposed pursuant to Article 83 in respect of an infringement referred to in paragraphs 4, 5 and 6 (BOOLEAN) |
| fn | `Art 83(2) the administrative fine is imposed in addition to, or instead of, a measure referred to in points (a) to (h) and (j) of Article 58(2)` | MAYBE BOOLEAN | the measure is one of those referred to in points (a) to (h) and (j) of Article 58(2) (BOOLEAN); how the fine relates to the measure (Art 83(2) how the fine relates to the measure) |
| fn | `Art 83(2) the supervisory authority gives due regard to the matters (a) to (k)` | MAYBE Duty outcome | the supervisory authority is deciding whether to impose an administrative fine or deciding on the amount of the administrative fine in an individual case (BOOLEAN); the matters that apply in the case (LIST OF Art 83(2) matter to which due regard is given); the matters to which the supervisory authority gave due regard (LIST OF Art 83(2) matter to which due regard is given) |
| rule | `Art 83(2) the supervisory authority must give due regard to the matters (a) to (k)` | DEONTIC Role in the Regulation Art 83(1) and (2) action | the supervisory authority is deciding whether to impose an administrative fine or deciding on the amount of the administrative fine in an individual case (BOOLEAN) |

#### `P9-art-83b`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 83(4) to (6) the tier of the infringement of the provision` | MAYBE Art 83(4) to (6) tier of administrative fine | provision (Art 83(4) to (6) infringed provision) |
| fn | `Art 83(4) to (6) an infringement of the provision is subject to administrative fines` | MAYBE BOOLEAN | provision (Art 83(4) to (6) infringed provision) |
| fn | `Art 83(4) to (6) the greatest administrative fine of the tier, in EUR` | NUMBER | tier (Art 83(4) to (6) tier of administrative fine); the infringer is an undertaking (BOOLEAN); the total worldwide annual turnover of the preceding financial year, in EUR (NUMBER) |
| fn | `Art 83(4) to (6) the greatest administrative fine for an infringement of the provision, in EUR` | MAYBE NUMBER | provision (Art 83(4) to (6) infringed provision); the infringer is an undertaking (BOOLEAN); the total worldwide annual turnover of the preceding financial year, in EUR (NUMBER) |
| fn | `Art 83(3) the cap applies to the total amount of the administrative fine` | MAYBE BOOLEAN | the controller or processor intentionally infringes provisions of this Regulation (BOOLEAN); the controller or processor negligently infringes provisions of this Regulation (BOOLEAN); the processing operations are the same or linked (BOOLEAN); the number of provisions of this Regulation infringed (NUMBER) |
| fn | `Art 83(3) the greatest fine of the provision, or 0 where paragraphs 4, 5 and 6 specify none` | NUMBER | provision (Art 83(4) to (6) infringed provision); the infringer is an undertaking (BOOLEAN); the total worldwide annual turnover of the preceding financial year, in EUR (NUMBER) |
| fn | `Art 83(3) the amount specified for the gravest infringement, in EUR` | MAYBE NUMBER | the provisions infringed (LIST OF Art 83(4) to (6) infringed provision); the infringer is an undertaking (BOOLEAN); the total worldwide annual turnover of the preceding financial year, in EUR (NUMBER) |
| fn | `Art 83(3) the total amount of the administrative fine does not exceed the amount specified for the gravest infringement` | MAYBE BOOLEAN | the cap applies (MAYBE BOOLEAN); the total amount of the administrative fine, in EUR (NUMBER); the amount specified for the gravest infringement, in EUR (MAYBE NUMBER) |

#### `P9-art-83c`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 83(7) the Member State may lay down the rules on whether and to what extent administrative fines may be imposed on the public authority or body` | MAYBE BOOLEAN | the body is a public authority or body established in that Member State (BOOLEAN) |
| fn | `Art 83(7) an administrative fine may be imposed on the public authority or body` | MAYBE BOOLEAN | the body is a public authority or body established in that Member State (BOOLEAN); the Member State has laid down rules on whether and to what extent administrative fines may be imposed on public authorities and bodies (BOOLEAN); those rules allow an administrative fine to be imposed on the body (BOOLEAN) |
| fn | `Art 83(7) the corrective powers of the supervisory authority pursuant to Article 58(2) are unaffected` | MAYBE BOOLEAN | the body is a public authority or body established in that Member State (BOOLEAN) |
| fn | `Art 83(8) the exercise by the supervisory authority of its powers under this Article is subject to appropriate procedural safeguards, including effective judicial remedy and due process` | MAYBE BOOLEAN | the supervisory authority exercises its powers under this Article (BOOLEAN) |
| fn | `Art 83(8) the position on the appropriate procedural safeguards, including effective judicial remedy and due process, in the exercise by the supervisory authority of its powers under this Article` | MAYBE Duty outcome | the supervisory authority exercises its powers under this Article (BOOLEAN); appropriate procedural safeguards apply in accordance with Union and Member State law (BOOLEAN); the safeguards include an effective judicial remedy (BOOLEAN); the safeguards include due process (BOOLEAN) |
| fn | `Art 83(9) this Article may be applied so that the fine is initiated by the competent supervisory authority and imposed by competent national courts` | MAYBE BOOLEAN | the legal system of the Member State does not provide for administrative fines (BOOLEAN); those legal remedies are effective (BOOLEAN); those legal remedies have an equivalent effect to the administrative fines imposed by supervisory authorities (BOOLEAN) |
| fn | `Art 83(9) the fines imposed are required to be effective, proportionate and dissuasive` | MAYBE BOOLEAN | the legal system of the Member State does not provide for administrative fines (BOOLEAN) |
| fn | `Art 83(9) the position on the fines imposed being effective, proportionate and dissuasive` | MAYBE Duty outcome | the legal system of the Member State does not provide for administrative fines (BOOLEAN); the fines imposed are effective (BOOLEAN); the fines imposed are proportionate (BOOLEAN); the fines imposed are dissuasive (BOOLEAN) |
| fn | `Art 83(9) the Member State notifies to the Commission the provisions it adopted by 25 May 2018` | MAYBE Duty outcome | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN); the date the Member State adopted them (DATE); the Member State has notified them to the Commission (BOOLEAN); the date the Member State notified them to the Commission (DATE); the date on which the question is asked (DATE) |
| rule | `Art 83(9) the Member State must notify to the Commission the provisions it adopted by 25 May 2018` | DEONTIC Art 83(9) party Art 83(9) action | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN); the time limit, as an instant on the trace's clock (NUMBER) |
| fn | `Art 83(9) the Member State notifies to the Commission, without delay, any subsequent amendment` | MAYBE Duty outcome | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN); the Member State notified it to the Commission without delay (BOOLEAN) |
| rule | `Art 83(9) the Member State must notify to the Commission, without delay, any subsequent amendment` | DEONTIC Art 83(9) party Art 83(9) action | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN) |

#### `P9-art-84`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 84(1) Member States are to lay down the rules on other penalties applicable to the infringement` | MAYBE BOOLEAN | the infringement is an infringement of this Regulation (BOOLEAN); Article 83 makes the infringement subject to administrative fines (MAYBE BOOLEAN) |
| fn | `Art 84(1) the Member State lays down the rules on other penalties and takes all measures necessary to ensure that they are implemented` | MAYBE Duty outcome | the Member State has laid down the rules on other penalties applicable to infringements of this Regulation (BOOLEAN); the Member State has taken all measures necessary to ensure that they are implemented (BOOLEAN) |
| rule | `Art 84(1) the Member State must lay down the rules on other penalties and take all measures necessary to ensure that they are implemented` | DEONTIC Art 84(1) party Art 84(1) action | the infringement is an infringement of this Regulation (BOOLEAN) |
| fn | `Art 84(1) such penalties are required to be effective, proportionate and dissuasive` | MAYBE BOOLEAN | the penalties are those laid down by a Member State under paragraph 1 (BOOLEAN) |
| fn | `Art 84(1) the position on such penalties being effective, proportionate and dissuasive` | MAYBE Duty outcome | the penalties are those laid down by a Member State under paragraph 1 (BOOLEAN); the penalties are effective (BOOLEAN); the penalties are proportionate (BOOLEAN); the penalties are dissuasive (BOOLEAN) |
| fn | `Art 84(2) the Member State notifies to the Commission the provisions it adopted by 25 May 2018` | MAYBE Duty outcome | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN); the date the Member State adopted them (DATE); the Member State has notified them to the Commission (BOOLEAN); the date the Member State notified them to the Commission (DATE); the date on which the question is asked (DATE) |
| rule | `Art 84(2) the Member State must notify to the Commission the provisions it adopted by 25 May 2018` | DEONTIC Art 84(2) party Art 84(2) action | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN); the time limit, as an instant on the trace's clock (NUMBER) |
| fn | `Art 84(2) the Member State notifies to the Commission, without delay, any subsequent amendment` | MAYBE Duty outcome | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN); the Member State notified it to the Commission without delay (BOOLEAN) |
| rule | `Art 84(2) the Member State must notify to the Commission, without delay, any subsequent amendment` | DEONTIC Art 84(2) party Art 84(2) action | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN) |

#### `P9-art-85`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 85(1) the processing is one that the Member State is to reconcile by law with the right to freedom of expression and information` | MAYBE BOOLEAN | the purpose of the processing (Art 85(1) purpose of the processing) |
| fn | `Art 85(1) the Member State reconciles by law the right to the protection of personal data with the right to freedom of expression and information` | MAYBE Duty outcome | the Member State has by law reconciled the right to the protection of personal data pursuant to this Regulation with the right to freedom of expression and information (BOOLEAN) |
| rule | `Art 85(1) the Member State must by law reconcile the right to the protection of personal data with the right to freedom of expression and information` | DEONTIC Art 85(1) party Art 85(1) action | the Member State has by law reconciled the right to the protection of personal data pursuant to this Regulation with the right to freedom of expression and information (BOOLEAN) |
| fn | `Art 85(2) the Member State is required to provide for exemptions or derogations from the chapter for the processing` | MAYBE BOOLEAN | the purpose of the processing (Art 85(1) purpose of the processing); chapter (Art 85(2) chapter of the Regulation); the exemptions or derogations are necessary to reconcile the right to the protection of personal data with the freedom of expression and information (BOOLEAN) |
| fn | `Art 85(2) the Member State provides for exemptions or derogations from the chapter for the processing` | MAYBE Duty outcome | the Member State is required to provide for exemptions or derogations from the chapter for the processing (MAYBE BOOLEAN); the Member State has provided for the exemptions or derogations (BOOLEAN) |
| rule | `Art 85(2) the Member State must provide for exemptions or derogations from the chapter for the processing` | DEONTIC Art 85(2) party Art 85(2) action | the Member State is required to provide for exemptions or derogations from the chapter for the processing (MAYBE BOOLEAN) |
| fn | `Art 85(3) the Member State notifies to the Commission the provisions it adopted` | MAYBE Duty outcome | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN); the Member State has notified them to the Commission (BOOLEAN) |
| rule | `Art 85(3) the Member State must notify to the Commission the provisions it adopted` | DEONTIC Art 85(3) party Art 85(3) action | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN) |
| fn | `Art 85(3) the Member State notifies to the Commission, without delay, any subsequent amendment` | MAYBE Duty outcome | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN); the Member State notified it to the Commission without delay (BOOLEAN) |
| rule | `Art 85(3) the Member State must notify to the Commission, without delay, any subsequent amendment` | DEONTIC Art 85(3) party Art 85(3) action | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN) |

#### `P9-art-86`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 86 the personal data in official documents may be disclosed by the authority or body` | MAYBE BOOLEAN | the personal data are in official documents (BOOLEAN); the documents are held by a public authority or a public body (BOOLEAN); the documents are held by a private body for the performance of a task carried out in the public interest (BOOLEAN); the disclosure is in accordance with Union or Member State law to which the authority or body is subject (BOOLEAN); the disclosure is in order to reconcile public access to official documents with the right to the protection of personal data pursuant to this Regulation (BOOLEAN) |

#### `P9-art-87`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 87 the Member State may further determine the specific conditions for the processing of the identifier` | MAYBE BOOLEAN | the processing is of a national identification number or any other identifier of general application (BOOLEAN) |
| fn | `Art 87 the identifier is used under appropriate safeguards for the rights and freedoms of the data subject` | MAYBE BOOLEAN | the processing is of a national identification number or any other identifier of general application (BOOLEAN); the Member State has further determined the specific conditions for the processing of the identifier (BOOLEAN); appropriate safeguards for the rights and freedoms of the data subject pursuant to this Regulation are in place (BOOLEAN) |

#### `P9-art-88`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 88(1) the Member State may provide for more specific rules by law or by collective agreements` | MAYBE BOOLEAN | how the rules are provided (Art 88(1) how the rules are provided); the rules are to ensure the protection of the rights and freedoms in respect of the processing of employees' personal data in the employment context (BOOLEAN); the purpose of the rules (Art 88(1) purpose of the rules) |
| fn | `Art 88(2) the rules include suitable and specific measures to safeguard the data subject's human dignity, legitimate interests and fundamental rights` | MAYBE Duty outcome | the rules are those provided for under paragraph 1 (BOOLEAN); the rules include suitable and specific measures to safeguard the data subject's human dignity, legitimate interests and fundamental rights (BOOLEAN); the matters that arise in the case (LIST OF Art 88(2) matter to which the measures have particular regard); the matters to which the measures have particular regard (LIST OF Art 88(2) matter to which the measures have particular regard) |
| rule | `Art 88(2) the Member State must include in those rules suitable and specific measures` | DEONTIC Art 88(2) party Art 88(2) action | the rules are those provided for under paragraph 1 (BOOLEAN) |
| fn | `Art 88(3) the Member State notifies to the Commission the provisions it adopted by 25 May 2018` | MAYBE Duty outcome | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN); the date the Member State adopted them (DATE); the Member State has notified them to the Commission (BOOLEAN); the date the Member State notified them to the Commission (DATE); the date on which the question is asked (DATE) |
| rule | `Art 88(3) the Member State must notify to the Commission the provisions it adopted by 25 May 2018` | DEONTIC Art 88(3) party Art 88(3) action | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN); the time limit, as an instant on the trace's clock (NUMBER) |
| fn | `Art 88(3) the Member State notifies to the Commission, without delay, any subsequent amendment` | MAYBE Duty outcome | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN); the Member State notified it to the Commission without delay (BOOLEAN) |
| rule | `Art 88(3) the Member State must notify to the Commission, without delay, any subsequent amendment` | DEONTIC Art 88(3) party Art 88(3) action | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN) |

#### `P9-art-89`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 89(1) the processing is subject to appropriate safeguards, in accordance with this Regulation, for the rights and freedoms of the data subject` | MAYBE BOOLEAN | the purpose of the processing (Art 5(1)(b) purpose of archiving, research or statistics) |
| fn | `Art 89(1) the position on appropriate safeguards, in accordance with this Regulation, for the rights and freedoms of the data subject` | MAYBE Duty outcome | the purpose of the processing (Art 5(1)(b) purpose of archiving, research or statistics); appropriate safeguards, in accordance with this Regulation, for the rights and freedoms of the data subject are in place (BOOLEAN) |
| fn | `Art 89(1) the safeguards are required to ensure that technical and organisational measures are in place` | MAYBE BOOLEAN | the purpose of the processing (Art 5(1)(b) purpose of archiving, research or statistics) |
| fn | `Art 89(1) the position on technical and organisational measures being in place` | MAYBE Duty outcome | the purpose of the processing (Art 5(1)(b) purpose of archiving, research or statistics); technical and organisational measures are in place (BOOLEAN); the measures are in place in order to ensure respect for the principle of data minimisation (BOOLEAN) |
| fn | `Art 89(1) the measures may include pseudonymisation` | MAYBE BOOLEAN | the purpose of the processing (Art 5(1)(b) purpose of archiving, research or statistics); those purposes can be fulfilled by pseudonymisation (BOOLEAN) |
| fn | `Art 89(1) the purposes are fulfilled by further processing which does not permit identification where they can be` | MAYBE Duty outcome | the purpose of the processing (Art 5(1)(b) purpose of archiving, research or statistics); those purposes can be fulfilled by further processing which does not permit or no longer permits the identification of data subjects (BOOLEAN); those purposes are fulfilled in that manner (BOOLEAN) |
| fn | `Art 89(1) the processing is in accordance with Article 89(1)` | MAYBE BOOLEAN | the purpose of the processing (Art 5(1)(b) purpose of archiving, research or statistics); appropriate safeguards, in accordance with this Regulation, for the rights and freedoms of the data subject are in place (BOOLEAN); technical and organisational measures are in place (BOOLEAN); the measures are in place in order to ensure respect for the principle of data minimisation (BOOLEAN); those purposes can be fulfilled by further processing which does not permit or no longer permits the identification of data subjects (BOOLEAN); those purposes are fulfilled in that manner (BOOLEAN) |
| fn | `Art 89(2) Union or Member State law may provide for derogations from the right` | MAYBE BOOLEAN | the purpose of the processing (Art 5(1)(b) purpose of archiving, research or statistics); right (Art 89(2) and (3) right of the data subject); the derogation is subject to the conditions and safeguards referred to in paragraph 1 (BOOLEAN); the rights are likely to render impossible or seriously impair the achievement of the specific purposes (BOOLEAN); the derogations are necessary for the fulfilment of those purposes (BOOLEAN) |
| fn | `Art 89(3) Union or Member State law may provide for derogations from the right` | MAYBE BOOLEAN | the purpose of the processing (Art 5(1)(b) purpose of archiving, research or statistics); right (Art 89(2) and (3) right of the data subject); the derogation is subject to the conditions and safeguards referred to in paragraph 1 (BOOLEAN); the rights are likely to render impossible or seriously impair the achievement of the specific purposes (BOOLEAN); the derogations are necessary for the fulfilment of those purposes (BOOLEAN) |
| fn | `Art 89(4) the derogations are excluded from the part of the processing` | MAYBE BOOLEAN | processing referred to in paragraphs 2 and 3 serves at the same time another purpose (BOOLEAN); the part of the processing is for the purposes referred to in those paragraphs (BOOLEAN) |

#### `P9-art-90`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 90(1) the Member State may adopt specific rules to set out the powers of the supervisory authorities in relation to the controller or processor` | MAYBE BOOLEAN | the controller or processor is subject, under Union or Member State law or rules established by national competent bodies, to an obligation of professional secrecy or other equivalent obligations of secrecy (BOOLEAN); the powers are those of the supervisory authorities laid down in points (e) and (f) of Article 58(1) (BOOLEAN); the rules are necessary and proportionate to reconcile the right of the protection of personal data with the obligation of secrecy (BOOLEAN) |
| fn | `Art 90(1) those rules apply with regard to the personal data` | MAYBE BOOLEAN | the rules are those adopted under the first sentence of paragraph 1 (BOOLEAN); the controller or processor has received the personal data as a result of, or has obtained them in, an activity covered by that obligation of secrecy (BOOLEAN) |
| fn | `Art 90(2) the Member State notifies to the Commission the provisions it adopted by 25 May 2018` | MAYBE Duty outcome | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN); the date the Member State adopted them (DATE); the Member State has notified them to the Commission (BOOLEAN); the date the Member State notified them to the Commission (DATE); the date on which the question is asked (DATE) |
| rule | `Art 90(2) the Member State must notify to the Commission the provisions it adopted by 25 May 2018` | DEONTIC Art 90(2) party Art 90(2) action | the Member State has adopted the provisions pursuant to the paragraph (BOOLEAN); the time limit, as an instant on the trace's clock (NUMBER) |
| fn | `Art 90(2) the Member State notifies to the Commission, without delay, any subsequent amendment` | MAYBE Duty outcome | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN); the Member State notified it to the Commission without delay (BOOLEAN) |
| rule | `Art 90(2) the Member State must notify to the Commission, without delay, any subsequent amendment` | DEONTIC Art 90(2) party Art 90(2) action | the Member State has adopted a subsequent amendment law or amendment affecting the provisions (BOOLEAN) |

#### `P9-art-91`

| kind | name | answers | inputs |
| --- | --- | --- | --- |
| fn | `Art 91(1) the comprehensive rules of the churches and religious associations or communities may continue to apply` | MAYBE BOOLEAN | churches and religious associations or communities in a Member State apply, at the time of entry into force of this Regulation, comprehensive rules relating to the protection of natural persons with regard to processing (BOOLEAN); those rules have been brought into line with this Regulation (BOOLEAN) |
| fn | `Art 91(2) the church or religious association is subject to the supervision of an independent supervisory authority` | MAYBE BOOLEAN | the church or religious association applies comprehensive rules in accordance with paragraph 1 (BOOLEAN) |
| fn | `Art 91(2) the position on the supervision of the church or religious association by an independent supervisory authority` | MAYBE Duty outcome | the church or religious association applies comprehensive rules in accordance with paragraph 1 (BOOLEAN); the church or religious association is subject to the supervision of an independent supervisory authority (BOOLEAN) |
| fn | `Art 91(2) the supervisory authority may be specific` | MAYBE BOOLEAN | the church or religious association applies comprehensive rules in accordance with paragraph 1 (BOOLEAN); the supervisory authority is specific (BOOLEAN); the specific supervisory authority fulfils the conditions laid down in Chapter VI of this Regulation (BOOLEAN) |

#### Types the modules declare

| module | type | constructors |
| --- | --- | --- |
| `P9-art-77` | `Art 77(1) where the complaint is lodged` | 4 |
| `P9-art-77` | `Art 77(2) action` | 1 |
| `P9-art-78` | `Art 78(4) action` | 1 |
| `P9-art-80` | `Art 80(1) what the body is mandated to do` | 4 |
| `P9-art-80` | `Art 80(2) what the body does independently of a data subject's mandate` | 3 |
| `P9-art-81` | `Art 81 party` | 1 |
| `P9-art-81` | `Art 81 action` | 3 |
| `P9-art-82` | `Art 82 action` | 2 |
| `P9-art-83` | `Art 83(1) and (2) action` | 2 |
| `P9-art-83` | `Art 83(2) how the fine relates to the measure` | 2 |
| `P9-art-83` | `Art 83(2) matter to which due regard is given` | 11 |
| `P9-art-83b` | `Art 83(4) to (6) tier of administrative fine` | 3 |
| `P9-art-83b` | `Art 83(4) to (6) infringed provision` | 48 |
| `P9-art-83c` | `Art 83(9) party` | 1 |
| `P9-art-83c` | `Art 83(9) action` | 2 |
| `P9-art-84` | `Art 84(1) party` | 1 |
| `P9-art-84` | `Art 84(1) action` | 1 |
| `P9-art-84` | `Art 84(2) party` | 1 |
| `P9-art-84` | `Art 84(2) action` | 2 |
| `P9-art-85` | `Art 85(1) purpose of the processing` | 5 |
| `P9-art-85` | `Art 85(1) party` | 1 |
| `P9-art-85` | `Art 85(1) action` | 1 |
| `P9-art-85` | `Art 85(2) chapter of the Regulation` | 8 |
| `P9-art-85` | `Art 85(2) party` | 1 |
| `P9-art-85` | `Art 85(2) action` | 1 |
| `P9-art-85` | `Art 85(3) party` | 1 |
| `P9-art-85` | `Art 85(3) action` | 2 |
| `P9-art-88` | `Art 88(1) how the rules are provided` | 3 |
| `P9-art-88` | `Art 88(1) purpose of the rules` | 9 |
| `P9-art-88` | `Art 88(2) matter to which the measures have particular regard` | 3 |
| `P9-art-88` | `Art 88(2) party` | 1 |
| `P9-art-88` | `Art 88(2) action` | 1 |
| `P9-art-88` | `Art 88(3) party` | 1 |
| `P9-art-88` | `Art 88(3) action` | 2 |
| `P9-art-89` | `Art 89(2) and (3) right of the data subject` | 8 |
| `P9-art-90` | `Art 90(2) party` | 1 |
| `P9-art-90` | `Art 90(2) action` | 2 |
