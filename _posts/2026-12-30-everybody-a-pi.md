---
layout: post
title: "If Everybody Becomes a PI, Who Checks the Work?"
date: 2026-12-30 07:00:00 +0900
description: "The head of Google Research says AI agents could give every scientist a virtual lab. His own example, a global flood model, shows why the hard part is now checking results."
tags: AI science verification floods peer-review
categories: notes
related_posts: false
---

A graduate student opens a laptop in the morning and finds that a team of AI agents has read the new papers, run forty model experiments and drafted three hypotheses overnight. In an interview published by _Nature_ last week, Yossi Matias, the head of Google Research, describes something close to this. Every scientist, he suggests, may soon have a virtual laboratory of agents, and in that sense "everybody could become a PI," a principal investigator who leads a research group (Dinneen 2026).

It is an exciting idea, and it comes from a company that sells AI. What makes the interview worth reading is that Matias also names what stands in the way: reviewing the flood of new papers, training people to lead, and above all verifying results. One of his own examples, Google's global flood model, comes from hydrology. It turns out to be a very good case for thinking about that last problem.

## 1. An autumn of mass-produced science

The interview came at the end of a remarkable three months.

- On 6 October, OpenAI posted **more than 700 mathematics preprints** generated entirely by AI. Some mathematicians celebrated the solution of long-standing problems, while others complained about being scooped or about being handed a pile of drafts to check (Castelvecchi 2026).
- On 15 December, Google published **a study of how scientists use AI**, based on about one million science-related interactions with its Gemini tools and surveys of more than 1,600 scientists (Codreanu et al. 2026).
- On 17 December, Anthropic released **hundreds of biological "conjectures,"** ideas that AI agents found in public databases and that are supported by computation but mostly untested in the laboratory. It also offered 100 million US dollars in grants to help researchers test them (Dolgin 2026).

In all three stories, producing ideas has become cheap. Someone still has to find out which ones are true.

## 2. The queue has moved

Google's own survey shows this shift (Figure 1a). AI users reported saving about eight hours a week, and two-thirds of them said they can now tackle questions that were impractical before. But about half of the respondents spend more than a quarter of the saved time checking what the AI produced. About 36% said their main bottleneck has moved downstream, to steps such as experiments, validation and writing, three times as many as the 12% who said it moved the other way.

![Left: survey shares of scientists reporting more checking, more low-quality papers and more untested hypotheses. Right: submissions to three AI conferences rising from 23,000 in 2023 to 74,000 in 2026](/assets/img/blog/2026-12-30-checking-bottleneck.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** (a) What scientists reported in surveys carried out in 2026. Some questions were put only to AI users. (b) Approximate submissions to three large AI conferences (ICLR, NeurIPS and ICML). Figure by Daeha Kim, based on numbers in Codreanu et al. (2026) and Jayaram and Cohen-Addad (2026)._

The picture is not one-sided. While 37% said their backlog of untested hypotheses has grown, 28% said it has shrunk. And 49% said low-quality papers are increasing, against 24% who saw fewer of them. The authors also warn that their sample should not be taken as representative of all scientists.

The pressure on peer review is easier to count. Submissions to three major AI conferences rose from about 23,000 in 2023 to more than 74,000 in 2026 (Figure 1b). Errors are slipping through as well: one analysis of 5.5 million articles estimated that around 128,000 citations in papers posted in 2025 pointed to works that do not exist (Cuxac and Gaillard 2026). I wrote about why this happens in [an earlier post on hallucination]({% post_url 2026-10-24-llm-hallucination %}).

Google's answer is more AI: a tool called Deep Review that checks the logic and mathematics of a manuscript and leaves the higher-level judgment to people. That may well help. But some kinds of checking cannot be solved by reading a paper more carefully, and floods are one of them.

## 3. A test case from hydrology

Matias offers flood forecasting as an example of what AI can do for society. In 2024, he and his colleagues published a model in _Nature_ that learned from thousands of river gauges and predicts floods in rivers that have no gauge at all (Nearing et al. 2024). They compared it with GloFAS, the leading global flood forecasting system. For floods that occur about once in five years, the AI model's forecasts five days ahead were about as reliable as GloFAS estimates for the same day. According to the interview, the system now covers 150 countries and two billion people.

This is a real advance on one of the oldest problems in our field, prediction in ungauged basins. But how good is the model in absolute terms? In February 2026, Li and colleagues reran the original evaluation code and asked how much the answer depends on two choices (Li et al. 2026a).

1. **What counts as a flood?** The original study compared the model with its own history. To use an example from the exchange: if a river's real 10-year flood is 1,000 m³/s but the model's is only 100 m³/s, a modeled flow above 100 counts as a correct prediction when the river passes 1,000. Li and colleagues used the observed threshold for both.
2. **What counts as on time?** The original study accepted a prediction within two days of the real event. Li and colleagues required the same day.

![Bars showing the share of floods missed and the share of false alarms for 10-, 50- and 100-year floods under three evaluation rules](/assets/img/blog/2026-12-30-flood-model-scoring.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** The same flood model scored in three ways, for same-day estimates pooled over all gauges. (a) Share of observed floods that the model missed. (b) Share of predicted floods that did not occur. Figure by Daeha Kim, based on numbers in Li et al. (2026a, 2026b)._

Under the strictest rules, the model missed about 94% of 10-year floods, and 93% of the 10-year floods it predicted were false alarms (Figure 2). Even under the original rules, the numbers were 66% and 68%. Li and colleagues concluded that the evidence does not yet support claims of readiness for real-world warnings.

## 4. The authors reply

The Google team and its partners, Matias among them, disagreed strongly (Nearing et al. 2026). Their main points deserve a fair hearing:

- **Ranking is what matters for early action.** A model that is always too low can still tell you that something unusual is coming. Judging a flood by the model's own history is standard practice in operational forecasting, they say, and the critics' scores are mathematically the wrong tool for measuring whether a model can tell events apart.
- **Same-day accuracy is not needed** for decisions such as moving relief supplies, and aid agencies usually act on 3- to 10-year floods, not 100-year ones.
- **The comparison still holds.** Even with a window of zero or one day, they say, the AI model gives at least four extra days of warning over GloFAS at similar or better accuracy.
- **Many places have nothing else.** In over a third of countries, river flood forecasting is absent or inadequate.

Li and colleagues answered that the two approaches measure different things, and that both are useful (Li et al. 2026b). Knowing that an unusual flood is coming is valuable. Knowing whether it means 100 or 1,000 m³/s decides who has to leave home. They also agreed that the AI model beats GloFAS under either approach. Both sides called for common standards and open model intercomparison.

I find this exchange more instructive than the interview itself. The dispute was not about a bug or a missing dataset; the critics used the original authors' own published code and model output. It was about **what a correct prediction means**, and the answer depends on whether you are sending blankets or ordering an evacuation. An AI agent can compute either score in seconds. Choosing the right one takes someone who knows what the forecast is for.

The interview's other climate example has the same feature. Matias says that AI guidance on flight altitude could cut contrails, the heat-trapping trails behind aircraft, by about half. In a randomized trial with American Airlines, the 112 flights that actually flew the suggested route formed 62% fewer contrails. Across all 1,232 flights marked as eligible for such a route, the reduction was 11.6% (Sankar et al. 2026). Both numbers are correct. The first describes how well the method works when it is used, and the second what happened in practice.

## 5. What being a PI means

If producing results becomes cheap, "becoming a PI" cannot mean only having many agents to command. The part of the job that remains is the part that was always hard: choosing a question that matters, deciding what evidence would settle it, noticing when a result is too good, and taking responsibility when it is wrong.

People usually learn these things by doing the slow work themselves: cleaning a messy discharge record, watching a model fail in a dry year, being asked an awkward question by a reviewer. If agents take over that work, we will have to teach judgment on purpose. For a small research group, I would start with three habits.

1. **Write down the test before running the agents.** Decide which score, which threshold and which benchmark answer the question, and why, before seeing any results.
2. **Report the unflattering version too.** Show how the conclusion changes under a stricter rule. This is the same advice as in [Push until it breaks]({% post_url 2026-11-17-push-until-it-breaks %}).
3. **Keep a few things done by hand.** Every student should calibrate at least one model, and check at least one AI-written analysis line by line, before directing a team of agents.

Observations become more valuable too. A thousand AI-generated hypotheses about a river can be tested only if someone has measured the river. In a world short of verification, a well-kept stream gauge is worth more than another model.

## 6. A few cautions

- **This is a company's view.** Matias leads the research arm of a company that sells these tools, and the survey was also led by Google. The interview itself notes that Google's emissions rose 18% in 2025 because of its AI data centers, a cost discussed in [my post on AI, water and carbon]({% post_url 2026-10-20-ai-water-carbon %}).
- **The flood dispute is not settled.** Figure 2 shows the critics' calculations. Metrics for 50- and 100-year floods rest on very few events, which is one reason the original authors left them out of the main paper. The operational system may also have changed since the 2024 study.
- **Fields differ.** A mathematical proof can often be checked by computer. A flood forecast can be checked only by waiting for floods and measuring them.

**Questions to think about**

1. For a flood warning in your town, which would you rather have: a model that ranks events well but gets the size wrong, or one that gets typical sizes right but misses the timing? Why?
2. If AI agents ran your next study overnight, what would you check first in the morning?
3. Which part of your own training taught you to recognize a wrong result? Could you have learned it by supervising an AI?

---

**한 줄 요약 (Korean summary).** Dinneen(2026)의 인터뷰에서 구글 리서치 책임자 Yossi Matias는 AI 에이전트 덕분에 누구나 연구책임자(PI)처럼 가상 연구실을 이끌 수 있다고 전망하면서도, 논문 심사와 인력 양성, 그리고 결과 검증이 새로운 병목이라고 말한다. 구글 연구진의 설문(Codreanu 등, 2026)에서도 응답자의 약 절반이 AI로 아낀 시간의 4분의 1 이상을 결과 확인에 쓴다고 답했다. 그가 예로 든 전 지구 홍수예측 모형은 기존 시스템(GloFAS)보다 우수하지만, Li 등(2026)이 관측 기준과 같은 날 발생이라는 엄격한 잣대로 다시 평가하자 10년 빈도 홍수의 약 94%를 놓친 것으로 나타났고, 원저자들은 그 평가 방식이 조기 대응이라는 목적에 맞지 않는다고 반박했다. 결과를 만드는 일이 쉬워질수록 무엇을 맞는 예측으로 볼지 정하고 관측으로 확인하는 능력이 연구자의 핵심 역할이 된다.

---

**References**

Castelvecchi, D. (2026). OpenAI posts 700 maths preprints online: Mathematicians are up in arms. _Nature_, News. [https://doi.org/10.1038/d41586-026-03196-8](https://doi.org/10.1038/d41586-026-03196-8)

Codreanu, M., Imas, A., Mateos-Garcia, J., et al. (2026). AI in Science: Early insights. Google, Google DeepMind and MIT FutureTech. [https://ai.google/static/documents/AIinScience2.0.pdf](https://ai.google/static/documents/AIinScience2.0.pdf)

Cuxac, P., & Gaillard, L. (2026). An increasing number of papers are citing articles that don't exist — and AI is to blame. _Nature_, News & Views. [https://www.nature.com/articles/d41586-026-03957-5](https://www.nature.com/articles/d41586-026-03957-5)

Dinneen, J. (2026). "Everybody could become a PI": Google research chief on how AI is changing science. _Nature_, News Q&A, 23 December 2026. [https://www.nature.com/articles/d41586-026-04157-x](https://www.nature.com/articles/d41586-026-04157-x)

Dolgin, E. (2026). Anthropic releases hundreds of AI biology "conjectures" — and offers $100 million for testing them. _Nature_, News. [https://doi.org/10.1038/d41586-026-04156-y](https://doi.org/10.1038/d41586-026-04156-y)

Jayaram, R., & Cohen-Addad, V. (2026). Analyzing technical documents with Deep Review. Google Research Blog. [https://research.google/blog/analyzing-technical-documents-with-deep-review/](https://research.google/blog/analyzing-technical-documents-with-deep-review/)

Li, K., Razavi, S., Maier, H. R., Hrachowitz, M., Nabavi, E., Harvey, N., Akhtar, K., & Unduche, F. (2026a). When are AI models ready for deployment? Reassessing Google's global AI flood forecasting system through the lens of responsible modelling. _Journal of Hydrology X_, 30, 100215. [https://doi.org/10.1016/j.hydroa.2026.100215](https://doi.org/10.1016/j.hydroa.2026.100215)

Li, K., Razavi, S., Maier, H. R., Hrachowitz, M., Nabavi, E., Harvey, N., Akhtar, K., & Unduche, F. (2026b). Response to Comment on "When are AI models ready for deployment? Reassessing Google's global AI flood forecasting system through the lens of responsible modelling". _Journal of Hydrology X_, 31, 100230. [https://doi.org/10.1016/j.hydroa.2026.100230](https://doi.org/10.1016/j.hydroa.2026.100230)

Nearing, G., Cohen, D., Dube, V., et al. (2024). Global prediction of extreme floods in ungauged watersheds. _Nature_, 627, 559–563. [https://doi.org/10.1038/s41586-024-07145-1](https://doi.org/10.1038/s41586-024-07145-1)

Nearing, G., Cohen, D., Kratzert, F., et al. (2026). Comment on "When are AI models ready for deployment? Reassessing Google's global AI flood forecasting system through the lens of responsible modelling". _Journal of Hydrology X_, 31, 100222 (summarized here from the authors' preprint). [https://doi.org/10.1016/j.hydroa.2026.100222](https://doi.org/10.1016/j.hydroa.2026.100222)

Sankar, T., Dean, T., Abbott, T., et al. (2026). Efficacy of scalable airline-led contrail avoidance. arXiv:2603.06909. [https://arxiv.org/abs/2603.06909](https://arxiv.org/abs/2603.06909)

_Figures by Daeha Kim, drawn with an original script: [2026-12-30-ai-verification-bottleneck.py](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-30-ai-verification-bottleneck.py)._
