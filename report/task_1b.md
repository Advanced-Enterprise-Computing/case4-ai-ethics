## P5 – Diversity, non-discrimination and fairness

**What the guidelines ask.** Data sets "may suffer from the inclusion of inadvertent historic bias, incompleteness and bad governance models", leading to discrimination against certain groups (AI HLEG, 2019, p. 18). Systems should serve all people, "regardless of their age, gender, abilities or characteristics" (p. 18), and affected stakeholders should be consulted throughout the life cycle (p. 19). The principle of fairness asks for "equal opportunity in terms of access to education" (p. 12).

**Why it matters for essay marking.** An AES system learns from pre-scored essays (Janiesch, 2026b, p. 2), so bias in past marks, or in who is represented in them, passes into the model as historical and representation bias (Mehrabi et al., 2021), and AES models have learnt such dataset biases (Singla et al., 2021). Through quantified proxies such as length or vocabulary (Janiesch, 2026b, p. 2), non-native speakers may be marked down for style rather than content. In TOEFL and GRE essays, human and machine scores were very similar across most groups, "but there were some notable exceptions" (Bridgeman et al., 2012), and native-language background can affect automated scores, so total fairness may not be achievable (Loukina et al., 2019).

**What Prof. Mark should do.**

- Train the AES system on double-marked essays from all candidate groups, checked for biased marks first (Art. 10(2)(f)–(g) AI Act).
- Before use and after updates, compare AES and human scores for each group, under one documented definition of fairness (Bridgeman et al., 2012; Loukina et al., 2019).
- A systematic gap stops second marking for that high-stakes exam type until it is fixed; affected low-stakes learners get human feedback.
- Candidates with disabilities keep a full human route, and candidates, teachers and examiners join every review (AI HLEG, 2019, p. 19).

**How to check it.** For each group, the exam board measures the mean difference and the agreement between AES and human scores; a gap above its limit stops the use, and pass rates by group are compared with the Disparate Impact ratio from our Case 2.

## P6 – Societal and environmental well-being

**What the guidelines ask.** The whole life cycle and supply chain should be assessed, "e.g. via a critical examination of the resource usage and energy consumption during training, opting for less harmful choices" (AI HLEG, 2019, p. 19). In areas such as education, AI can enhance social skills but "can equally contribute to their deterioration", so its effects "must therefore be carefully monitored and considered" (p. 19). The impact on institutions and society at large should be assessed too (p. 19).

**Why it matters for essay marking.** Once learners know how the AES system marks, they adapt their writing to exploit its weaknesses (Janiesch, 2026b, p. 3), and the measure changes what it measures: amplified performativity (Janiesch, 2026b, p. 2). Models that treat essays as "word-soups" and even reward false facts (Parekh et al., 2020) would teach a whole school system to write for the machine. Yet AES does not get tired, so it can prevent "tick and flick" (Janiesch, 2026b, p. 1), and researchers see even greater potential in formative feedback than in marking (Janiesch, 2026b, p. 2). Training large NLP models has substantial financial and environmental costs (Strubell et al., 2019).

**What Prof. Mark should do.**

- Start with low-stakes formative feedback, and spend the marking time saved on richer human feedback, not just on fewer examiners.
- Reward content and argument, change the prompts every session, and test again when essays drift towards length or keyword stuffing (see P2).
- Every examiner keeps marking full scripts alone each session, so the human check in high-stakes exams keeps its value.
- Choose the smallest model with the required accuracy, ask vendors for energy figures, and ask schools how AES changes teaching (AI HLEG, 2019, p. 19; Strubell et al., 2019).

**How to check it.** Each session, the exam board tracks the feedback learners receive, signs of gaming (length, rare words, keywords), examiner agreement in double-marking and energy per scored essay. The pillar holds while signs of gaming stay stable and examiner agreement does not fall.

## P7 – Accountability

**What the guidelines ask.** Auditability means "the enablement of the assessment of algorithms, data and design processes" (AI HLEG, 2019, p. 19), and where fundamental rights are affected, AI systems "should be able to be independently audited" (p. 20). Negative impacts must be reported, with protection for whistle-blowers, and trade-offs documented: "In situations in which no ethically acceptable trade-offs can be identified, the development, deployment and use of the AI system should not proceed in that form" (p. 20). And "accessible mechanisms should be foreseen that ensure adequate redress" (p. 20).

**Why it matters for essay marking.** Makers and operators can no longer fully predict how learning machines behave, so the traditional ways of assigning responsibility fail (Matthias, 2004), yet a wrong mark still needs someone who answers for it. Through propagation of legitimation, where inferred information takes its legitimacy from the original data (Janiesch, 2026b, p. 2), an AES score could borrow the exam board's authority without earning it. Raji et al. (2020) close this accountability gap with an internal audit across the life cycle that yields an audit report.

**What Prof. Mark should do.**

- The exam board stays responsible for every mark and names an owner for the AES system, such as a senior examiner.
- Besides the internal audit (Raji et al., 2020), an independent audit comes before any high-stakes use and regularly after it (AI HLEG, 2019, p. 20).
- Every AES score, explanation, examiner decision and override is logged and kept for at least six months (Art. 12 and Art. 26(6) AI Act).
- Every candidate can ask for a human re-mark, and a successful appeal corrects the grade (Art. 22(3) GDPR); low-stakes learners can ask a teacher.
- Examiners are informed before introduction (Art. 26(7) AI Act), and the system is suspended when monitoring shows a risk (Art. 26(5) AI Act).

**How to check it.** Audits happen on schedule, and every appeal is decided with a documented reason. The pillar holds when appeals change the mark no more often for AES-marked scripts than for others.

## References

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
