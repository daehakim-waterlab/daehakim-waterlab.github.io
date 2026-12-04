---
layout: post
title: "If AI can write the report, what does a grade measure? Responsible assessment in the AI era"
date: 2026-12-05 05:30:00 +0900
description: "A Stanford Accelerator for Learning and ETS white paper argues that assessment must move from single test events and finished products toward continuous evidence of how people learn, with AI used carefully and humans kept responsible for decisions."
tags: education assessment artificial-intelligence teaching
categories: notes
related_posts: false
---

Every instructor has noticed it by now. A lab report or a homework set arrives polished, well organized and correct, and we can no longer be sure what it tells us about the student who submitted it. The grade still measures something. The question is what.

A white paper from the Stanford Accelerator for Learning, written with researchers from ETS, the organization behind tests such as the GRE and TOEFL, takes this question seriously (McGee et al., 2026). It summarizes a meeting held at Stanford on 29 January 2026, where about 100 people from research, technology companies, schools and universities discussed how assessment should change now that AI is part of both learning and testing. It is a conference summary, not a research study, but it gathers the main arguments in one place.

## 1. Why traditional assessment is under strain

The paper's starting point is a mismatch that existed before AI: learning is a process, but assessment is mostly an event. A final exam or a submitted report shows whether a student arrived at a correct answer, and often says little about how they got there.

Generative AI turns this mismatch into a problem of **validity**, the degree to which evidence supports what we conclude from a score. Students can now produce high-quality work without doing the learning that the work was meant to show. In that case, the paper warns, assessment may end up measuring skill with the technology rather than the skill we care about. A finished product is no longer reliable evidence of human capability on its own.

AI also enters on the other side, in scoring. According to ETS researchers at the meeting, scoring is the most common use of AI in assessment today, and it brings its own validity threats:

- **Construct-irrelevant variance.** An AI scorer for a science test may reward good writing rather than scientific reasoning. If that systematically helps or hurts particular groups of students, it becomes a fairness problem.
- **Construct underrepresentation.** The scorer captures only part of what the assessment is meant to measure.
- **Generalization and training data.** Models may fail in contexts or for groups that were not in their training data.
- **Calibration.** Humans and AI may pay attention to different things when applying the same rubric.

At the same time, what we should measure is changing. The paper points to AI literacy and to "durable skills" such as critical thinking, creativity, collaboration and adaptability, and cites the World Economic Forum's estimate that employers expect 39% of workers' core skills to change by 2030. The difficulty is that these constructs are poorly defined. Even AI literacy has no agreed definition, although an OECD and European Commission framework will feed into a PISA assessment of media and AI literacy in 2029.

![Diagram of four stages of assessment, from producing work to making decisions, with the risks AI introduces at each stage and the responsible responses discussed in the white paper](/assets/img/blog/2026-12-05-assessment-chain.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** Where AI enters the assessment process, and the responses discussed in the white paper. Figure by Daeha Kim, summarizing McGee et al. (2026)._

## 2. From test events to systems of evidence

The central proposal is to move from isolated **testing events** to **systems of inference**: building up evidence about a learner from many sources over time, and drawing conclusions from the accumulated record rather than from one score.

Several kinds of evidence were discussed:

- **Process data:** how students work through a task, including revisions, steps and time, not just the final answer.
- **Conversation-based assessment:** AI agents that ask follow-up questions so learners can show what they understand through dialogue.
- **Scenario-based and role-play tasks:** AI generates realistic situations, or acts as a partner to assess social skills.
- **Portfolios:** collections of work that show growth and application over a course or program.
- **Live demonstrations:** described at the meeting as the most authentic evidence of what someone can do, but expensive to run at scale.
- **Stealth and continuous assessment:** signals collected from everyday learning, which may reduce test anxiety and "assessment fatigue."

Figure 2 shows the idea with a toy example. A student's skill grows during a semester. Two exams sample it twice, with error. Graded reports produced with AI help look excellent all semester and say nothing about the growth. Many small, noisy, low-stakes observations, combined over time, recover the trajectory with a stated uncertainty.

![Two panels from a simulation: a true skill curve with two exam scores and consistently high AI-assisted product scores, and many noisy low-stakes observations smoothed into an inferred trajectory with an uncertainty band](/assets/img/blog/2026-12-05-assessment-evidence.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** An illustrative simulation, not data from the white paper. (a) A student's true skill (black), two exam scores with measurement error, and grades on AI-assisted final products, which stay high regardless of skill. (b) Thirty-four noisy low-stakes observations combined with a kernel smoother into an estimated trajectory with ±2 standard errors. Figure by Daeha Kim._

The paper is careful not to throw out summative assessment. High-stakes exams still have a role. The aim is for formative and summative assessment to serve clear and complementary purposes, so that no single test has the final word on a learner. It also notes a practical limit: more data does not automatically mean better insight. AI-based scoring of open responses may need more validity evidence than traditional scoring, and collecting that evidence costs money.

## 3. Trust, transparency and the people in the loop

The paper keeps returning to two requirements, validity and fairness. Several points from the discussion stood out to me:

- **Humans stay responsible.** Developers should avoid products that make fully automated high-stakes decisions, such as admissions or certification. The conclusion puts it simply: AI cannot be held accountable for the consequences of assessment decisions; people can.
- **Trust does not require seeing everything.** Emma Brunskill used the analogy of a microwave: we trust it without understanding its electronics, because there is a broader system of safeguards. What users need is to know what a system can reliably do and where it may fail.
- **Transparency has limits.** Revealing every detail of a scoring system can create vulnerabilities; some parts may need protecting to keep results trustworthy.
- **Data need rules.** Passive data collection raises harder ethical and privacy questions the more of it there is. One proposal is that learners should know why their data are used and be able to remove them from particular uses.
- **Infrastructure comes first.** Many school districts lack the basic data systems that AI-supported assessment assumes.

The paper ends with recommendations for four groups. **Education systems** should pilot continuous and portfolio-based assessment in low-stakes settings and train teachers to interpret richer evidence. **Researchers** should define new constructs such as AI literacy in operational terms and develop validity standards for AI scoring. **Developers** should build for learning and interpretability rather than speed, keep humans in the loop and test across diverse learners. **Funders** should pay for validation and shared infrastructure, not only for new tools.

## 4. A few thoughts

**A hydrologist's reading.** The shift the paper describes is familiar from monitoring. For decades, water quality was judged from occasional grab samples. Continuous sensors changed what we could see, including events that grab samples missed entirely. But they also brought new problems: sensor drift, gaps, enormous data volumes and the temptation to over-interpret. Continuous assessment will face the same trade-offs. More observations help only if each one is calibrated and we are honest about uncertainty, which is the point of Figure 2.

**What it suggests for university courses.** For an engineering course, the practical message is to grade more of the process and less of the polished product. Asking students to explain their modeling choices in person, keeping version histories of code, using short oral checks, and asking them to critique an AI-generated answer all produce evidence that AI cannot easily supply on the student's behalf. None of this needs new technology. I have written about the [strengths and failure modes of LLMs for writing and coding]({% post_url 2026-10-21-llm-writing-coding %}); students who understand those failure modes are already showing the kind of AI literacy the paper wants to measure.

**Cautions.** This is a summary of one meeting, not an empirical study, and the paper says so. It reports what speakers said, often without data, and many of the tools it describes are still in research. It was produced with ETS, whose business is assessment, so it is natural that the solution it sees is better and broader assessment. Some readers will also worry that "continuous evidence" can become continuous surveillance; the paper raises this risk but does not resolve it. And, fittingly, the authors disclose that ChatGPT was used for minor editing and an AI tool summarized the breakout sessions.

**Questions to think about**

1. In your own course, which assignments would still tell you what a student can do if every student used AI to complete them?
2. Continuous assessment could reduce the weight of single exams, but it also means more data about students. Where would you draw the line?
3. How would you define and measure "AI literacy" for students in your field?

---

**한 줄 요약 (Korean summary).** McGee 등(2026)은 2026년 1월 스탠퍼드에서 열린 회의에서 나온 논의를 정리해, 생성형 AI가 과제의 완성물만으로는 학생의 실력을 판단하기 어렵게 만들고, AI 채점도 글솜씨 같은 측정 대상과 무관한 요소를 반영하는 등 타당도와 공정성 문제를 낳는다고 지적했다. 그 대안으로 한 번의 시험이 아니라 과정 데이터, 대화형 평가, 포트폴리오, 시연처럼 여러 증거를 시간에 걸쳐 쌓아 판단하는 "추론 체계"로의 전환을 제안하되, 고부담 시험의 역할은 유지하고 AI 활용 소양처럼 아직 정의가 모호한 역량은 먼저 명확히 정의해야 한다고 강조한다. 신뢰를 위해서는 사람이 최종 판단에 참여하고, 입학이나 자격 같은 고부담 결정을 AI에만 맡기지 않으며, 데이터 이용 목적을 투명하게 밝혀야 한다는 것이 핵심이다. 실증 연구가 아니라 평가 기관과 함께 만든 회의 요약이라는 한계는 있지만, 공학 수업에서도 완성된 보고서보다 모델링 선택의 설명, 코드 이력, 구두 점검처럼 과정을 평가하는 쪽으로 무게를 옮겨야 한다는 점을 생각하게 한다.

---

**Reference**

McGee, N. J., Thille, C., Choi, I., Ercikan, K., & Hau, I. C. (2026). _Responsible assessment in the AI era: Key insights from a future-focused convening_. Stanford Accelerator for Learning, Stanford University. [https://acceleratelearning.stanford.edu/story/white-paper-responsible-student-assessments-in-the-ai-era/](https://acceleratelearning.stanford.edu/story/white-paper-responsible-student-assessments-in-the-ai-era/)

_The figures are original. The Python scripts that produce them are available on GitHub: [Figure 1](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-05-assessment-chain.py) and [Figure 2](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-05-assessment-evidence.py)._
