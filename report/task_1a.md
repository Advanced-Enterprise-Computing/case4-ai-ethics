## P1 – Human agency and oversight

**What the guidelines ask.** AI systems "should support human autonomy and decision-making", with a fundamental rights impact assessment where they can harm fundamental rights (AI HLEG, 2019, p. 15). Users have the right not to be subject to a decision based solely on automated processing that significantly affects them, and oversight works as human-in-the-loop, human-on-the-loop or human-in-command (p. 16). And "the less oversight a human can exercise over an AI system, the more extensive testing and stricter governance is required" (p. 16).

**Why it matters for essay marking.** One mark can move a candidate across a grade boundary, and Prof. Mark finds automated high-stakes marking too risky, "even as a second marker" (Janiesch, 2026b, p. 3). The GDPR grants candidates the same right (Art. 22(1) GDPR). The AI Act lists "AI systems intended to be used to evaluate learning outcomes" as high-risk (Annex III 3(b) AI Act), and their overseers must be able to override and stop them while staying aware of automation bias (Art. 14(4) AI Act). People do over-rely on automated advice (Parasuraman & Manzey, 2010), so an examiner who sees the AES score first may simply confirm it.

**What Prof. Mark should do.**

- High-stakes, human-in-the-loop: an examiner marks every script, the AES system is at most a second marker, and a senior examiner settles discrepancies.
- Examiners mark before they see the AES score, can always overrule it, and are trained in its limits (Art. 26(2) AI Act).
- Low-stakes, human-on-the-loop: the AES system scores practice tests directly, teachers check samples, and learners can always ask for a human.
- Human-in-command: after a fundamental rights impact assessment, the exam board decides per exam type whether to use AES, and can stop it at any time (Art. 14(4)(e) AI Act).

**How to check it.** Every high-stakes mark in the logs carries an examiner's decision, and the share of discrepancies settled against the AES system is reported each exam session. A share near zero signals a rubber stamp.

## P2 – Technical robustness and safety

**What the guidelines ask.** AI systems must resist attacks such as "data poisoning" (AI HLEG, 2019, p. 16). They need a fallback plan, for example to ask "for a human operator before continuing", and where errors cannot be avoided, they should "indicate how likely these errors are" (p. 17). Results must be reliable and reproducible.

**Why it matters for essay marking.** AES can be tricked: a score stayed the same with as much as 20% of an essay changed, and three added words raised the score of a 350-word essay by an absolute 50% (Janiesch, 2026b, p. 2). Once students know how the AI marks, they exploit its weaknesses (p. 3). AES models are "highly overstable", as up to 25% unrelated content did not lower scores (Kabra et al., 2022); a scoring system accepted up to 60% of short answers made of shuffled words (Ding et al., 2020); and false facts raised scores (Parekh et al., 2020). Agreement with human raters, the usual proof of quality, hides this (Kabra et al., 2022).

**What Prof. Mark should do.**

- Validate each exam type before use with the evidence of Williamson et al. (2012): fit with the purpose, agreement with human scores, relation to other measures, generalizability and subgroup impact (see P5).
- Before every release, test with meaningless words, keywords, off-topic passages, shuffled words and false facts (Kabra et al., 2022; Ding et al., 2020). Adversarial training helps but does not solve the problem (Ding et al., 2020).
- Fallback: unusual or low-confidence scripts go to an examiner in high-stakes exams and to a teacher in low-stakes use.
- Declare the accuracy per exam type (Art. 15(3) AI Act), attach a confidence value to every score, and freeze the model for each exam session.

**How to check it.** For each release, the share of manipulated test essays whose score does not drop stays below the exam board's limit, and agreement with human double-marking is reported per exam type.

## P3 – Privacy and data governance

**What the guidelines ask.** AI systems "must guarantee privacy and data protection throughout a system's entire lifecycle", including what they generate about a person (AI HLEG, 2019, p. 17). Data may contain "socially constructed biases, inaccuracies, errors and mistakes", which must be addressed before training, and "only duly qualified personnel with the competence and need to access individual's data should be allowed to do so" (p. 17).

**Why it matters for essay marking.** The Court of Justice of the European Union (CJEU, 2017) ruled that a candidate's written answers in a professional examination, and the examiner's comments on them, are personal data, so the GDPR covers every script, score and log. AES learns from pre-scored essays (Janiesch, 2026b, p. 2), but training on old scripts is a new purpose, which purpose limitation restricts (Art. 5(1)(b) GDPR); the sheet calls this de-contextualisation and recombination (p. 2). An external service such as ChatGPT (p. 3) would take scripts out of the organisation. And a systematic, automated evaluation of people with significant effects needs a data protection impact assessment first (Art. 35(1) and (3)(a) GDPR).

**What Prof. Mark should do.**

- Carry out the data protection impact assessment before the pilot.
- Train and test on old scripts only with a clear legal basis, pseudonymised, and after informing candidates.
- Have training essays double-marked and checked for errors and unfair marks first (p. 17; see P5).
- Only examiners and authorised staff see scripts and scores; vendors work only under contract and never train their own models on them.
- Delete high-stakes scripts and scores once appeals and audits are over, and low-stakes drafts once the feedback is given (Art. 5(1)(e) GDPR), but keep the AES logs for at least six months (Art. 26(6) AI Act).

**How to check it.** A signed data protection impact assessment exists before the pilot, every training dataset has a documented source, legal basis and deletion date, and access logs show no unauthorised access.

## P4 – Transparency

**What the guidelines ask.** The data and processes behind a decision "should be documented to the best possible standard", and where it has a significant impact on people's lives, "it should be possible to demand a suitable explanation", "adapted to the expertise of the stakeholder concerned" (AI HLEG, 2019, p. 18). People have the right to know that they interact with an AI system and to learn its accuracy and limitations (p. 18). Without an explanation, "a decision cannot be duly contested" (p. 13).

**Why it matters for essay marking.** Of a system that cannot tell you why it gave a score, Prof. Mark says "it's harder to claim that it's a trustworthy system" (Janiesch, 2026b, p. 3), yet transformer models such as ChatGPT explain themselves only partly (p. 3). The models tested by Parekh et al. (2020) treat essays as "word-soups", where a few words decide the score. Affected persons have the right to "clear and meaningful explanations of the role of the AI system in the decision-making procedure and the main elements of the decision taken" (Art. 86(1) AI Act).

**What Prof. Mark should do.**

- Tell candidates before the exam where and how the AES system is used: as second marker in high-stakes exams, for direct feedback in low-stakes tests (Art. 26(11) AI Act).
- Score per rubric, with the passages behind each criterion, so examiners can check a score and candidates can contest it (Kumar & Boulanger, 2020).
- Keep a fact sheet per model version, and log every AES score with its model version and the human decision (Art. 12 AI Act).
- Tell examiners each exam type's accuracy and limits, and explain plainly to candidates and in detail to auditors (p. 18; Art. 13 AI Act).

**How to check it.** Every AES score in the logs has a rubric-level explanation and a model version, and surveys show that candidates and examiners can use them to understand or contest a mark.

## References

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
- Williamson, D. M., Xi, X., & Breyer, F. J. (2012). A framework for evaluation and use of automated scoring. *Educational Measurement: Issues and Practice, 31*(1), 2–13. https://doi.org/10.1111/j.1745-3992.2011.00223.x
