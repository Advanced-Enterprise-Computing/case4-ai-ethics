# Project plan

## Deadline

- The report is due on Moodle on **Mon 14.12 at midnight** ("Fällig: 15.12.2026, 00:00").
- Every part is on GitHub by **Sat 12.12 at night**, so Sunday is left for the review and the PDF.
- We present this case on **Tue 15.12 at 12:00**.

## Deliverables

- One PDF with all names and matriculation numbers on the front page. It's built with `tools/report_pdf/` and never committed.
- **Task 1:** the pillars and the foundation of how Prof. Mark's exam board should approach AI-based automated essay scoring (AES), based on ethical guidelines of our choice. We build on the EU Ethics Guidelines for Trustworthy AI (AI HLEG, 2019).
- **Task 2:** the ethical issues of AES and how to address them, through all five steps of the Markkula Center's Framework for Ethical Decision Making.
- About 5 slides as a PDF for the presentation.

## Roles and files (decided by Mohamed, team lead)

| Who | Part | File |
|---|---|---|
| Ahmed Abdelrazek | Task 1, pillars P1–P4: human agency and oversight; technical robustness and safety; privacy and data governance; transparency | `report/task_1a.md` |
| Ahmed Farag | Task 1, pillars P5–P7: diversity, non-discrimination and fairness; societal and environmental well-being; accountability | `report/task_1b.md` |
| Mohamed Gomaa | The Task 1 intro, the foundation and the house figure; Task 2; the PDF and the slides | `report/task_1.md`, `report/task_2.md`, `report/img/` |

Only a file's owner edits it.

## Task 1: the house of trustworthy essay marking

Task 1 is drawn as a house:
- **Roof:** the goal, in Prof. Mark's words: humans with machines assess humans, and people never end up serving the machine.
- **Foundation** (`report/task_1.md`): trustworthy AI is lawful, ethical and robust (AI HLEG, 2019, p. 2). It rests on fundamental rights and four ethical principles: respect for human autonomy, prevention of harm, fairness and explicability (pp. 11–13).
- **Seven pillars** (`report/task_1a.md`, `report/task_1b.md`): the guidelines' seven requirements (p. 14), each turned into concrete rules for AES at TheAssessmentOrganization.

Each brief below fixes the guideline points, the case facts, the measures, the check and the sources, so the seven pillars read as one design.

### The model all seven pillars share

Figure 1 of the case sheet sorts AES along two dimensions: low-stakes vs. high-stakes, and short answers vs. long essays. All pillars use one model of who marks:

- **High-stakes exams** (final exams, certificates): a qualified examiner marks every script. The AES system is at most a second marker: it marks the same script, and a discrepancy above a set threshold goes to a senior examiner, who decides. The AES system never issues a high-stakes mark on its own.
- **Low-stakes assessments** (practice tests, feedback on drafts): the AES system may give scores and feedback directly. Teachers check samples and can correct them, and learners can always ask for a human.
- **Step by step:** low-stakes use comes first. Second marking in high-stakes exams starts only for exam types where the tests in P2 and P5 pass.

### Terms (use exactly these)

- **AES system** for the AI, not "the tool" or "the AI marker".
- **examiner**, a qualified human marker; **senior examiner**, who settles discrepancies.
- **candidate** in exams; **learner** in low-stakes practice.
- **the exam board**, and **TheAssessmentOrganization** in one word, as in the sheet.
- **high-stakes** and **low-stakes**; **short answers** and **long essays**.

### Format (the same for all seven)

- One section per pillar, with this heading and these four bold labels:

```
## P1 – Human agency and oversight

**What the guidelines ask.** 2–3 sentences: the requirement and its parts, as the guidelines state them, with page numbers.

**Why it matters for essay marking.** 3–5 sentences: the risk for AES, tied to the facts in the case sheet and to the sources in the brief.

**What Prof. Mark should do.**

- 3–5 bullet points, one concrete measure each, in 1–2 sentences. Say where high-stakes and low-stakes exams differ.

**How to check it.** 1–2 sentences: what to measure, and which result shows that the pillar holds.
```

- 230–320 words per pillar, without the heading.
- Use the pillar names exactly as in the guidelines, as in the headings below.
- Every fact must come from the brief or from the cited source. No invented numbers.
- Cite in APA style:
  - the guidelines with the page, e.g. (AI HLEG, 2019, p. 16); the Task 1 intro introduces the abbreviation
  - the case sheet as (Janiesch, 2026b)
  - studies as usual, e.g. (Kabra et al., 2022)
  - laws by name and article, e.g. (Art. 22(1) GDPR), (Art. 14(4) AI Act)
  - short quotes in double quotes, with the page where there is one
- `report/task_1a.md` and `report/task_1b.md` have no `# Task 1` heading; `report/task_1.md` holds the Task 1 intro.
- End each file with `## References`: one `- ` line per source cited, copied exactly from the list for your part below.

### P1 – Human agency and oversight
- The guidelines (AI HLEG, 2019, pp. 15–16):
  - AI systems "should support human autonomy and decision-making" (p. 15). Where an AI system can negatively affect fundamental rights, a fundamental rights impact assessment should be done before development (p. 15).
  - Human agency: users "should be able to make informed autonomous decisions regarding AI systems". Key to this is the right not to be subject to a decision based solely on automated processing when it produces legal effects or similarly significantly affects them (p. 16).
  - Human oversight works through three approaches (p. 16):
    - human-in-the-loop (HITL): "the capability for human intervention in every decision cycle of the system"
    - human-on-the-loop (HOTL): intervention in the design cycle, and monitoring of the system's operation
    - human-in-command (HIC): overseeing the system's overall activity and deciding when and how to use it, including not using it and overriding its decisions
  - "the less oversight a human can exercise over an AI system, the more extensive testing and stricter governance is required" (p. 16).
- Why it matters (case and sources):
  - In high-stakes exams, one mark can move a candidate across a grade boundary, and Prof. Mark finds automated marking there too risky, even as a second marker. His goal is that people never end up serving the machine (Janiesch, 2026b).
  - The law: candidates have the right not to be subject to a decision based solely on automated processing that significantly affects them (Art. 22(1) GDPR), Where such decisions are allowed, the safeguards include at least the right to human intervention, to express one's point of view and to contest the decision (Art. 22(3) GDPR).
  - The AI Act lists "AI systems intended to be used to evaluate learning outcomes" as high-risk (Annex III 3(b) AI Act). The people who oversee such a system must be enabled to understand and monitor it, stay aware of automation bias, interpret its output, decide not to use it or override it, and stop it (Art. 14(4) AI Act).
  - Automation bias is a known risk: people tend to over-rely on automated advice (Parasuraman & Manzey, 2010). An examiner who sees the AES score first may simply confirm it, and then the human check exists only on paper.
- Measures for Prof. Mark:
  - High-stakes, human-in-the-loop: the shared model above. An examiner marks every script, the AES system is at most a second marker, a senior examiner settles discrepancies, and the AES system never issues a high-stakes mark alone.
  - Examiners mark first, without seeing the AES score, and can always overrule it. Oversight goes to people with "the necessary competence, training and authority" (Art. 26(2) AI Act), so examiners are trained in the system's limits.
  - Low-stakes, human-on-the-loop: the AES system gives practice scores and feedback directly; teachers check samples, and learners can always ask a human.
  - Human-in-command: the exam board decides for each exam type whether AES is used at all, and can stop it at any time (Art. 14(4)(e) AI Act). Before the first use, it carries out a fundamental rights impact assessment (AI HLEG, 2019, p. 15). Art. 27 AI Act requires one from public bodies and from private entities that provide public services.
- Check: every high-stakes mark in the logs carries an examiner's decision (100%), and the share of discrepancies settled against the AES system is reported every exam session. A share near zero is a warning sign that the human check has become a rubber stamp.
- Links: P2 (the tests before second marking starts), P7 (appeals).
- Sources: AI HLEG (2019), Janiesch (2026b), GDPR (European Parliament & Council, 2016), AI Act (European Parliament & Council, 2024), Parasuraman & Manzey (2010).

### P2 – Technical robustness and safety
- The guidelines (AI HLEG, 2019, pp. 16–17):
  - Resilience to attack: attacks may target the data ("data poisoning"), the model ("model leakage") or the infrastructure, and adversarial attacks can change the data and the system's behaviour (p. 16).
  - Fallback plan: for example, the system switches "from a statistical to rule-based procedure", or asks "for a human operator before continuing" (p. 17).
  - Accuracy: when occasional inaccurate predictions cannot be avoided, the system should "indicate how likely these errors are". Results must also be reliable and reproducible (p. 17).
- Why it matters (case and sources):
  - The sheet: AES can be tricked by complex but meaningless words or by small superficial changes. With as much as 20% of an essay's content changed, the score stayed the same, and adding three words to a 350-word essay raised it by an absolute 50%. Once students know how the AI marks, they adapt their writing to its weaknesses (Janiesch, 2026b).
  - Research confirms it:
    - AES models are "highly overstable": adding up to 25% content unrelated to the question did not lower the score, and irrelevant content raised it on average (Kabra et al., 2022).
    - For short answers, up to 60% of adversarial answers made by randomly shuffling the words of real answers were accepted by a state-of-the-art scoring system (Ding et al., 2020).
    - Adding false facts such as "the world is flat" increased essay scores (Parekh et al., 2020).
  - High agreement hides this. Intellimetric agreed with human raters within one point 97% of the time (Janiesch, 2026b), but most papers that propose AES models show their quality only through agreement with human raters, which ignores the many features of essay scoring (Kabra et al., 2022).
- Measures for Prof. Mark:
  - Validate each exam type before any use, with the evidence Williamson et al. (2012) set out for automated scoring that complements human scoring in high-stakes tests: fit with the assessment's purpose, agreement with human scores, relation to independent measures, generalizability across tasks and test forms, and impact on subgroups (see P5).
  - Run adversarial tests before every release: complex but meaningless words, added keywords, off-topic passages, shuffled words and false facts (Kabra et al., 2022; Ding et al., 2020). Adversarial training improves robustness considerably but does not solve the problem completely (Ding et al., 2020), so the tests stay.
  - Fallback: scripts the system finds unusual (very short, off-topic, suspected gaming, low confidence) go to an examiner, the guidelines' "human operator" (p. 17). Detection models can flag such adversarial essays with high accuracy (Singla et al., 2021).
  - Show the accuracy: declare agreement and error rates per exam type (Art. 15(3) AI Act requires the accuracy metrics in the instructions for use), and attach a confidence value to every score (p. 17).
  - Reproducibility and security: the same script gets the same score; the model version is frozen for each exam session and re-tested after every update; training data and the model are protected against poisoning and leaks (p. 16).
- Check: for each release, the share of manipulated test essays whose score does not drop stays below a limit the exam board sets, and agreement with human double-marking is reported per exam type.
- Links: P4. Explaining the marking criteria is fine, but publishing the model's weak spots invites gaming, so the weak spots must be fixed, not hidden.
- Sources: AI HLEG (2019), Janiesch (2026b), Kabra et al. (2022), Ding et al. (2020), Parekh et al. (2020), Singla et al. (2021), Williamson et al. (2012), AI Act. Use at least Kabra et al., Ding et al. and Williamson et al.

### P3 – Privacy and data governance
- The guidelines (AI HLEG, 2019, p. 17):
  - AI systems "must guarantee privacy and data protection throughout a system's entire lifecycle", including the information they generate about a person (p. 17).
  - Quality and integrity of data: collected data "may contain socially constructed biases, inaccuracies, errors and mistakes", which must be addressed before training, and the integrity of the data must be ensured (p. 17).
  - Access to data: protocols set out who may access data and when; "only duly qualified personnel with the competence and need to access individual's data should be allowed to do so" (p. 17).
- Why it matters (case and sources):
  - Exam scripts are personal data. The Court of Justice of the European Union ruled that a candidate's written answers in a professional examination and the examiner's comments on them are personal data (CJEU, 2017). So the GDPR covers every script, every AES score and every log.
  - AES learns from large sets of pre-scored essays (Janiesch, 2026b). Using old candidates' scripts to train or test a model is a new purpose, which purpose limitation restricts (Art. 5(1)(b) GDPR). The sheet calls this de-contextualisation (data used outside its original context) and recombination (new information built from such data) (Janiesch, 2026b).
  - If the AES system runs as an external cloud service, like ChatGPT, which the sheet names, the scripts leave the organisation.
  - A systematic and extensive evaluation of people by automated processing, on which decisions are based that significantly affect them, needs a data protection impact assessment before it starts (Art. 35(1), (3)(a) GDPR). AES in exams fits this description.
- Measures for Prof. Mark:
  - Carry out the data protection impact assessment before the pilot.
  - Use scripts for marking. Use old scripts for training and testing only with a clear legal basis, with names and candidate numbers removed, and after telling candidates.
  - Data quality: training essays are double-marked by trained examiners and checked for errors and unfair marks before training (p. 17; see P5).
  - Access and vendors: only examiners and authorised staff see scripts and scores; a vendor processes them only under contract and may not use them to train its own models.
  - Retention: delete scripts, scores and logs once appeals and audits are over (storage limitation, Art. 5(1)(e) GDPR), but keep the AES logs for at least six months (Art. 26(6) AI Act). The retention plan must meet both.
- Check: a signed data protection impact assessment before the pilot; every training dataset has a documented source, legal basis and deletion date; access logs show no unauthorised access.
- Links: P5 (data quality and bias), P7 (logs for audits and appeals).
- Sources: AI HLEG (2019), CJEU (2017), GDPR, AI Act, Janiesch (2026b). At the first mention, write "the Court of Justice of the European Union (CJEU, 2017)".

### P4 – Transparency
- The guidelines (AI HLEG, 2019, pp. 13 and 18):
  - Traceability: the data sets and processes behind the AI system's decision, including data gathering, data labelling and the algorithms used, "should be documented to the best possible standard" (p. 18).
  - Explainability: "Whenever an AI system has a significant impact on people's lives, it should be possible to demand a suitable explanation of the AI system's decision-making process". The explanation should be timely and "adapted to the expertise of the stakeholder concerned". Explainability and accuracy may have to be traded off (p. 18).
  - Communication: people have the right to be informed that they are interacting with an AI system, and should have the option of human interaction where needed. The system's capabilities and limitations, including its level of accuracy, should be communicated (p. 18).
  - Without an explanation, "a decision cannot be duly contested" (p. 13).
- Why it matters (case and sources):
  - Prof. Mark's view of trust: to trust is to make yourself vulnerable to someone you believe has your best interest at heart. A system that can't tell you why it gave a score is, in his words, "harder to claim that it's a trustworthy system". Early AES systems were black boxes even to their makers, and transformer models such as ChatGPT give only partial explanations (Janiesch, 2026b).
  - Research shows why explanations matter. The models tested by Parekh et al. (2020) treat essays as "word-soups", where a few words matter much more than the rest. Rubric-level scores are the first layer of explanation behind a holistic score, and explanation models can help give students personalised, formative feedback (Kumar & Boulanger, 2020).
  - The AI Act:
    - high-risk systems must be transparent enough for deployers to interpret their output (Art. 13(1) AI Act)
    - deployers must inform people that they are subject to such a system (Art. 26(11) AI Act)
    - affected persons have the right to "clear and meaningful explanations of the role of the AI system in the decision-making procedure and the main elements of the decision taken" (Art. 86(1) AI Act)
- Measures for Prof. Mark:
  - Tell candidates before the exam where and in which role the AES system is used: second marker, or feedback in low-stakes tests (Art. 26(11) AI Act; p. 18).
  - Score per rubric (scoring criterion), with the passages that drove each criterion, so examiners can check the score and candidates can contest it (Kumar & Boulanger, 2020; Art. 86(1) AI Act).
  - Keep a fact sheet per model version: training data, who marked it, validation results, known limits. Log every AES score with its model version and the human decision (traceability; Art. 12 AI Act requires automatic logs).
  - Tell examiners the system's accuracy and limits for each exam type, for example that off-topic text can fool it (p. 18; Art. 13 AI Act).
  - Adapt the explanation to the reader: short and plain for candidates, detailed for examiners and auditors (p. 18).
- Check: every AES score in the logs has a rubric-level explanation and a model version, and a survey of candidates and examiners shows that the explanations help them understand or contest a mark.
- Links: P2 (explain the criteria, not the weak spots), P7 (appeals use the explanations).
- Sources: AI HLEG (2019), Janiesch (2026b), Parekh et al. (2020), Kumar & Boulanger (2020), AI Act.

### P5 – Diversity, non-discrimination and fairness
- The guidelines (AI HLEG, 2019, pp. 12 and 18–19):
  - Avoidance of unfair bias: data sets "may suffer from the inclusion of inadvertent historic bias, incompleteness and bad governance models", which could lead to prejudice and discrimination against certain groups (p. 18).
  - Accessibility and universal design: systems should be usable by all people, "regardless of their age, gender, abilities or characteristics" (p. 18).
  - Stakeholder participation: consult the stakeholders who may be affected throughout the system's life cycle, also after deployment (p. 19).
  - The principle of fairness asks for "equal opportunity in terms of access to education" (p. 12).
- Why it matters (case and sources):
  - AES learns to predict scores from pre-scored essays (Janiesch, 2026b), so any bias in past human marks, or in who is represented in the data, passes into the model: historical and representation bias in the terms of Mehrabi et al. (2021). Singla et al. (2021) found that AES models had learnt dataset biases.
  - The sheet warns about quantified proxies: measurable features such as length or vocabulary stand in for quality (Janiesch, 2026b). Candidates who write differently, such as non-native speakers, may then be marked down for their style rather than their content.
  - Evidence from large testing programmes:
    - In TOEFL and GRE essays, human and machine scores were very similar across most gender, ethnic and country groups, "but there were some notable exceptions", and policies were developed so that the differences had minimal impact on final scores (Bridgeman et al., 2012).
    - Native-language background can affect automated scores. Total fairness may not be achievable, because different definitions of fairness need different solutions (Loukina et al., 2019).
  - The AI Act requires providers to examine training, validation and test data for possible biases, and to take measures to detect, prevent and mitigate them (Art. 10(2)(f)–(g) AI Act).
- Measures for Prof. Mark:
  - Training data: essays from all candidate groups (for example native and non-native speakers, regions, school types), double-marked by trained examiners and checked for biased marks before training (Art. 10(2)(f)–(g) AI Act).
  - Subgroup tests before use and after every update: compare AES and human scores for each group (Bridgeman et al., 2012). Choose and document the definition of fairness the exam board uses, since not all can be met at once (Loukina et al., 2019).
  - If a group shows a systematic gap, the AES system is not used for that exam type until the gap is fixed.
  - Accessibility: candidates with disabilities and adjusted exam conditions keep a full human route.
  - Involve candidates, teachers and examiners in the design and the reviews (p. 19).
- Check: for each group, the average difference between AES and human scores, and their agreement. A gap above the limit the exam board sets stops the use. Pass rates by group can be compared with the Disparate Impact ratio from our Case 2.
- Links: P2 (subgroup impact is part of validation), P3 (data quality).
- Sources: AI HLEG (2019), Janiesch (2026b), Mehrabi et al. (2021), Singla et al. (2021), Bridgeman et al. (2012), Loukina et al. (2019), AI Act.

### P6 – Societal and environmental well-being
- The guidelines (AI HLEG, 2019, p. 19):
  - Sustainability: the system's development, deployment and use, and its entire supply chain, should be assessed, "e.g. via a critical examination of the resource usage and energy consumption during training, opting for less harmful choices" (p. 19).
  - Social impact: exposure to social AI systems in all areas of life, "be it in education, work, care or entertainment", may change social agency and relationships. AI can enhance social skills, but it "can equally contribute to their deterioration", so the effects "must therefore be carefully monitored and considered" (p. 19).
  - Society and democracy: the impact on institutions, democracy and society at large should be assessed (p. 19).
- Why it matters (case and sources):
  - Amplified performativity and gaming (Janiesch, 2026b): when learners and teachers know what the AES system rewards, they write for the machine, and the measure starts to change what it measures. Models that reward "word-soups" and even false facts (Parekh et al., 2020) would make writing worse. That is people serving the machine across a whole school system.
  - AES can also help. It doesn't get tired, so it can prevent "tick and flick", where markers give less feedback as the pile grows, and researchers saw an even greater potential for formative feedback than for summative marking (Janiesch, 2026b).
  - The human check only works if examiners still mark well on their own, so their expertise must not fade.
  - Universities and employers rely on exam grades. Wrong or distrusted grades harm more than the candidates: they harm the institution of the exam itself (p. 19).
  - Training large NLP models has substantial financial and environmental costs (Strubell et al., 2019), and the sheet names foundation models such as ChatGPT among today's tools (Janiesch, 2026b).
- Measures for Prof. Mark:
  - Start with low-stakes formative feedback, so learners benefit before AES touches grades. Use the marking time saved for richer human feedback, not only for fewer examiners.
  - Guard against writing for the machine: the marking criteria reward content and argument, the prompts change every session, and trends that suit the system (longer texts, keyword stuffing) trigger new tests (see P2).
  - Keep the examiners' skills: every examiner keeps marking full scripts on their own every session.
  - Choose the smallest model that reaches the required accuracy, and ask vendors for their energy figures (p. 19; Strubell et al., 2019).
  - Ask schools and teachers how AES changes teaching (p. 19; see P5).
- Check: every exam session, track the feedback learners get, the essay features that suggest gaming (length, rare words, keywords), the examiners' agreement with double-marking, and the energy use per scored essay.
- Links: P2 (gaming), P5 (stakeholders).
- Sources: AI HLEG (2019), Janiesch (2026b), Parekh et al. (2020), Strubell et al. (2019).

### P7 – Accountability
- The guidelines (AI HLEG, 2019, pp. 19–20):
  - Auditability: "the enablement of the assessment of algorithms, data and design processes" (p. 19). In applications affecting fundamental rights, AI systems "should be able to be independently audited" (p. 20).
  - Minimisation and reporting of negative impacts: protection for whistle-blowers, NGOs, trade unions and others who report concerns, and impact assessments such as red teaming before and during development, deployment and use (p. 20).
  - Trade-offs: acknowledged, evaluated, reasoned and documented. "In situations in which no ethically acceptable trade-offs can be identified, the development, deployment and use of the AI system should not proceed in that form" (p. 20).
  - Redress: "accessible mechanisms should be foreseen that ensure adequate redress", with particular attention to vulnerable persons or groups (p. 20).
- Why it matters (case and sources):
  - The responsibility gap: the makers and operators of learning machines can no longer fully predict how they will behave, so the traditional ways of assigning responsibility fail (Matthias, 2004). A wrong mark must still have someone who answers for it.
  - The sheet names two limitations that fit here (Janiesch, 2026b): auditing by non-experts, where non-experts judge complex expert work from open performance data, and propagation of legitimation, where inferred information takes its legitimacy from the original data. An AES score could borrow the exam board's authority without having earned it.
  - Raji et al. (2020) propose an internal audit that runs through the whole development life cycle. Each stage produces documents that together form an audit report, to close the accountability gap.
  - The AI Act requires automatic logs (Art. 12 AI Act) and makes the deployer responsible for oversight, monitoring, keeping the logs and informing workers (Art. 26 AI Act).
- Measures for Prof. Mark:
  - The exam board stays responsible for every mark, whoever proposed it, and names an owner for the AES system, for example a senior examiner.
  - Audits: an internal audit through the life cycle (Raji et al., 2020), and an independent audit before high-stakes use and at regular intervals after it (p. 20).
  - Logs: every AES score, explanation, examiner decision and override, kept for appeals and audits (Art. 12 AI Act; at least six months, Art. 26(6) AI Act).
  - Appeals and redress: every candidate can ask for a human re-mark, and a successful appeal corrects the grade (p. 20; Art. 22(3) GDPR).
  - Reporting and stopping: examiners are informed before the system is introduced (Art. 26(7) AI Act) and can report problems without fear (p. 20). The system is suspended when monitoring shows a risk (Art. 26(5) AI Act). Every trade-off is documented, and where no acceptable one exists for an exam type, AES is not used there (p. 20).
- Check: audits happen on schedule; every appeal is decided with a documented reason; the share of appeals that change the mark is compared between scripts with and without AES; reported problems are fixed within a set time.
- Links: P1 (oversight), P3 (how long logs are kept), P4 (appeals use the explanations).
- Sources: AI HLEG (2019), Janiesch (2026b), Matthias (2004), Raji et al. (2020), AI Act, GDPR.

### References for P1–P4 (Abdelrazek)

- Court of Justice of the European Union. (2017). *Nowak v Data Protection Commissioner* (Case C-434/16, ECLI:EU:C:2017:994). https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62016CJ0434
- Ding, Y., Riordan, B., Horbach, A., Cahill, A., & Zesch, T. (2020). Don't take "nswvtnvakgxpm" for an answer – The surprising vulnerability of automatic content scoring systems to adversarial input. *Proceedings of the 28th International Conference on Computational Linguistics*, 882–892. https://doi.org/10.18653/v1/2020.coling-main.76
- European Parliament & Council of the European Union. (2016). Regulation (EU) 2016/679 (General Data Protection Regulation). *Official Journal of the European Union, L 119*. http://data.europa.eu/eli/reg/2016/679/oj
- European Parliament & Council of the European Union. (2024). Regulation (EU) 2024/1689 (Artificial Intelligence Act). *Official Journal of the European Union, L 2024/1689*. http://data.europa.eu/eli/reg/2024/1689/oj
- High-Level Expert Group on Artificial Intelligence. (2019). *Ethics guidelines for trustworthy AI*. European Commission. https://doi.org/10.2759/346720
- Janiesch, C. (2026b). *Case 4: AI ethics* [Case sheet]. Advanced Enterprise Computing, Chair of Enterprise Computing, TU Dortmund University.
- Kabra, A., Bhatia, M., Singla, Y. K., Li, J. J., & Shah, R. R. (2022). Evaluation toolkit for robustness testing of automatic essay scoring systems. *Proceedings of the 5th Joint International Conference on Data Science & Management of Data (9th ACM IKDD CODS and 27th COMAD)*, 90–99. https://doi.org/10.1145/3493700.3493765
- Kumar, V., & Boulanger, D. (2020). Explainable automated essay scoring: Deep learning really has pedagogical value. *Frontiers in Education, 5*, Article 572367. https://doi.org/10.3389/feduc.2020.572367
- Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors, 52*(3), 381–410. https://doi.org/10.1177/0018720810376055
- Parekh, S., Singla, Y. K., Chen, C., Li, J. J., & Shah, R. R. (2020). *My teacher thinks the world is flat! Interpreting automatic essay scoring mechanism* (arXiv:2012.13872). arXiv. https://doi.org/10.48550/arXiv.2012.13872
- Singla, Y. K., Parekh, S., Singh, S., Li, J. J., Shah, R. R., & Chen, C. (2021). *AES systems are both overstable and oversensitive: Explaining why and proposing defenses* (arXiv:2109.11728). arXiv. https://doi.org/10.48550/arXiv.2109.11728
- Williamson, D. M., Xi, X., & Breyer, F. J. (2012). A framework for evaluation and use of automated scoring. *Educational Measurement: Issues and Practice, 31*(1), 2–13. https://doi.org/10.1111/j.1745-3992.2011.00223.x

### References for P5–P7 (Farag)

- Bridgeman, B., Trapani, C., & Attali, Y. (2012). Comparison of human and machine scoring of essays: Differences by gender, ethnicity, and country. *Applied Measurement in Education, 25*(1), 27–40. https://doi.org/10.1080/08957347.2012.635502
- European Parliament & Council of the European Union. (2016). Regulation (EU) 2016/679 (General Data Protection Regulation). *Official Journal of the European Union, L 119*. http://data.europa.eu/eli/reg/2016/679/oj
- European Parliament & Council of the European Union. (2024). Regulation (EU) 2024/1689 (Artificial Intelligence Act). *Official Journal of the European Union, L 2024/1689*. http://data.europa.eu/eli/reg/2024/1689/oj
- High-Level Expert Group on Artificial Intelligence. (2019). *Ethics guidelines for trustworthy AI*. European Commission. https://doi.org/10.2759/346720
- Janiesch, C. (2026b). *Case 4: AI ethics* [Case sheet]. Advanced Enterprise Computing, Chair of Enterprise Computing, TU Dortmund University.
- Loukina, A., Madnani, N., & Zechner, K. (2019). The many dimensions of algorithmic fairness in educational applications. *Proceedings of the Fourteenth Workshop on Innovative Use of NLP for Building Educational Applications*, 1–10. https://doi.org/10.18653/v1/W19-4401
- Matthias, A. (2004). The responsibility gap: Ascribing responsibility for the actions of learning automata. *Ethics and Information Technology, 6*(3), 175–183. https://doi.org/10.1007/s10676-004-3422-1
- Mehrabi, N., Morstatter, F., Saxena, N., Lerman, K., & Galstyan, A. (2021). A survey on bias and fairness in machine learning. *ACM Computing Surveys, 54*(6), 1–35. https://doi.org/10.1145/3457607
- Parekh, S., Singla, Y. K., Chen, C., Li, J. J., & Shah, R. R. (2020). *My teacher thinks the world is flat! Interpreting automatic essay scoring mechanism* (arXiv:2012.13872). arXiv. https://doi.org/10.48550/arXiv.2012.13872
- Raji, I. D., Smart, A., White, R. N., Mitchell, M., Gebru, T., Hutchinson, B., Smith-Loud, J., Theron, D., & Barnes, P. (2020). Closing the AI accountability gap: Defining an end-to-end framework for internal algorithmic auditing. *Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency*, 33–44. https://doi.org/10.1145/3351095.3372873
- Singla, Y. K., Parekh, S., Singh, S., Li, J. J., Shah, R. R., & Chen, C. (2021). *AES systems are both overstable and oversensitive: Explaining why and proposing defenses* (arXiv:2109.11728). arXiv. https://doi.org/10.48550/arXiv.2109.11728
- Strubell, E., Ganesh, A., & McCallum, A. (2019). Energy and policy considerations for deep learning in NLP. *Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics*, 3645–3650. https://doi.org/10.18653/v1/P19-1355

## Task 2: the Markkula framework

Mohamed writes `report/task_2.md`: the five steps of the Framework for Ethical Decision Making (Markkula Center for Applied Ethics, 2021), applied to AES at TheAssessmentOrganization.
1. Identify the ethical issues.
2. Get the facts: what is known and what isn't, the stakeholders, the options.
3. Evaluate the options through the six lenses: rights, justice, utilitarian, common good, virtue and care ethics.
4. Choose an option and test it.
5. Implement it and reflect on the outcome: a pilot with measures and stop rules.

## Report PDF

From the repo folder, with the private `team.json` (names, matriculation numbers, emails) one folder up:

```bash
python3 tools/report_pdf/make_pdf.py --team ../team.json --out ../case4_report.pdf
```

The PDF stays outside the repo.

## Git

- `git pull` before you start. Write only in your own files (your report file and your progress file), then commit and push on `main`.
- Commit messages: "Add pillars 1 to 4" (Abdelrazek) and "Add pillars 5 to 7" (Farag).
- Course material (the case sheet, the slides) never goes into this repo.
