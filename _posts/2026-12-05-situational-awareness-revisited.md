---
layout: post
title: "Situational Awareness, two and a half years later: checking a 2024 forecast of AGI"
date: 2026-12-05 02:40:00 +0900
description: "Leopold Aschenbrenner's 2024 essay series predicted AGI by 2027 by extrapolating trends in compute, algorithms and investment. A summary of its argument, and a check of its numbers against what had been measured by late 2026."
tags: artificial-intelligence scaling-laws forecasting data-centers
categories: notes
related_posts: false
---

In June 2024, Leopold Aschenbrenner, who had worked on OpenAI's superalignment team, published a 165-page essay series called _Situational Awareness: The Decade Ahead_ (Aschenbrenner, 2024). Its claim was bold: artificial general intelligence (AGI), systems that can do the work of an AI researcher, is "strikingly plausible" by 2027, and superintelligence could follow within a few years. The essay spread widely, partly because it did not rest on intuition. It rested on counting.

It has been two and a half years, so the essay can now be checked. This post summarizes its argument and compares its numbers with what has been measured since. I have written about the [scaling of AI compute]({% post_url 2026-10-29-ai-scaling-compute %}) and about [how fast AI demand might grow]({% post_url 2026-11-07-ai-demand-peak %}); this post uses many of the same sources.

## 1. The argument: count the orders of magnitude

The core method is simple. Aschenbrenner tracks progress in **orders of magnitude (OOMs)**, factors of ten, of "effective compute," and he adds up three sources:

- **Physical compute.** The compute used to train frontier models had been growing about 0.5 OOM per year (roughly 3× per year), far faster than Moore's law, because companies were spending much more.
- **Algorithmic efficiency.** Better methods let a model reach the same performance with less compute, also about 0.5 OOM per year according to the estimates he cited.
- **"Unhobbling."** Models are held back by obvious limits: they answer in a few hundred tokens, cannot use tools and do not work on long tasks. Removing these limits, for example by letting models "think" for many thousands of tokens and act as agents, would add large gains that do not show up in the compute numbers.

GPT-2 to GPT-4 was about 4.5–6 OOMs of effective compute and took models from roughly preschool to smart-high-school level, in his analogy. Adding the trends, he expected another 3–6 OOMs (best guess about 5) by the end of 2027, plus the step from chatbot to agent. Another jump of that size, he argued, would bring models that can work as "drop-in remote workers," including AI researchers.

The rest of the essay follows from that claim:

- **An intelligence explosion.** Millions of automated AI researchers could compress a decade of algorithmic progress into a year, leading quickly to superintelligence.
- **The trillion-dollar cluster.** The largest training clusters would grow about tenfold every two years, from about 1 gigawatt (GW) and US\\$10s of billions around 2026 to about 10 GW in 2028 and about 100 GW, more than 20% of US electricity production, by 2030.
- **Security and alignment.** The leading labs' secrets and model weights were poorly protected against state actors, and reliably controlling systems much smarter than us remained an unsolved technical problem.
- **Geopolitics.** He framed AI as a race between the United States and China and predicted that by 2027–2028 the US government would run some form of national AGI project, which he called "The Project."

He was explicit about the uncertainty. The main risks he named were the "data wall," the running out of human-written text to train on, and the possibility that unhobbling would not go as far as he expected.

## 2. The compute numbers have held up

The quantitative core of the essay has done well (Figure 1).

- **Training compute.** Epoch AI estimates that the compute used for frontier training runs has grown about 4.2× per year since 2018, a little faster than the 0.5 OOM per year he assumed (Epoch AI, 2025).
- **Algorithms.** The best published estimate is that the compute needed for a given level of language-model performance halves about every eight months, about 2.8× per year (Ho et al., 2024). This is close to his number, but it is not an independent test, because it covers 2012–2023, the same period he extrapolated from. The leading labs no longer publish their gains.
- **Clusters.** His table put the largest cluster at about one million H100-equivalent chips and 1 GW around 2026. Epoch AI's estimates in October 2026 put the two largest sites at about 1 GW each, and xAI's Colossus 2 was projected at about 1.4 million H100-equivalents in 2026 (Epoch AI, 2026).

Combining the measured rates for compute and algorithms gives about 4.3 OOMs over 2023–2027, inside his range of 3–6 but a little below his best guess of 5. That combination is my extrapolation, not a measurement.

![Two panels: cumulative effective compute since GPT-4 under the essay's assumptions and under measured trend rates, and the largest training cluster projected by the essay compared with Epoch AI estimates](/assets/img/blog/2026-12-05-sa-ooms.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** (a) Effective compute above GPT-4 (2023) in orders of magnitude: the essay's best guess and range, and the measured rates for training compute (4.2× per year) and algorithmic efficiency (2.8× per year) extrapolated to 2027. (b) The largest training cluster in H100-equivalent chips: the essay's projection with its power estimates, and Epoch AI's estimates for mid-2024 and 2026. Figure by Daeha Kim, drawn from Aschenbrenner (2024), Epoch AI (2025, 2026) and Ho et al. (2024)._

## 3. Unhobbling arrived quickly

The essay's most specific technical prediction was a "test-time compute overhang": models could do far more if they were allowed to think much longer before answering. His table translated tokens into human working time, from a few minutes of thought for a few hundred tokens to a workweek for hundreds of thousands.

Three months later, OpenAI released o1, the first widely used reasoning model, which improved steadily as it was allowed to think longer (OpenAI, 2024). Since then, the length of software tasks that AI agents can complete half of the time has doubled about every seven months from 2019 to 2025 (Kwa et al., 2025), and even faster since 2024, as I described in the [scaling post]({% post_url 2026-10-29-ai-scaling-compute %}). The data wall also played out roughly as he described: making pretraining bigger paid off less than before, and the labs turned to reinforcement learning and longer reasoning.

## 4. Money moved faster, revenue and use moved slower

On investment, the essay looked extravagant in 2024 and conservative now (Figure 2). It projected about US\\$500 billion of AI investment worldwide in 2026; the four largest US cloud companies alone guided to about US\\$725–750 billion of capital spending for 2026 (secondary reports of company guidance; Yahoo Finance, 2026a), not all of it for AI. In 2024 the essay expected NVIDIA's data-center revenue to reach about US\\$25 billion a quarter soon; in the quarter ending July 2026 it was about US\\$89 billion (NVIDIA, 2026).

Revenue is the weaker part. The essay's milestone was a single big tech company earning US\\$100 billion a year from AI by about mid-2026. By August 2026, OpenAI and Anthropic together had passed about US\\$105 billion of annualized revenue, according to press reports (Yahoo Finance, 2026b), so neither company had reached it alone. Revenue has grown fast, but spending has grown faster.

The bigger gap is in how AI is used. Almost everyone has tried it, but work has not been rebuilt around it: AI assisted about 6.3% of US work hours in the second quarter of 2026 (FRED Blog, 2026), and about one in five US businesses used AI to produce goods or services in May 2026 (US Census Bureau, 2026). The essay acknowledged this in a footnote, noting that general-purpose technologies take time to diffuse, and expected agents to bypass the problem by being as easy to onboard as a new employee. So far, adoption looks more like the slow history of earlier office technologies that I described in the [demand post]({% post_url 2026-11-07-ai-demand-peak %}).

Power is where the essay is furthest from official projections. It expected AI to need about 20% of US electricity production by 2028. The US Department of Energy's report from Lawrence Berkeley National Laboratory found that all data centers used about 4.4% of US electricity in 2023 and projected 6.7–12% by 2028 (Shehabi et al., 2024). Both are projections, and the official one could also prove too low, but the gap is large.

![Dot chart showing the ratio of observed or officially projected values to the essay's numbers for compute growth, algorithmic efficiency, cluster size, investment and power](/assets/img/blog/2026-12-05-sa-scorecard.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** Ratio of the values measured by 2026 (blue), or officially projected (grey), to the numbers in the essay. A value of 1 means the essay was right. The investment figure compares the essay's worldwide AI investment with the capital spending of only four companies, much but not all of it for AI. *The algorithmic estimate covers 2012–2023 and is not independent of the essay. Figure by Daeha Kim, drawn from Aschenbrenner (2024), Epoch AI (2025, 2026), Ho et al. (2024), press reports of company guidance and Shehabi et al. (2024)._

## 5. The rest cannot be checked yet

The claims that matter most are still open. AGI by 2027 has one year left, and the evidence points both ways: agents now complete software tasks that take people many hours, but they are not yet drop-in remote workers. There has been no visible intelligence explosion. The US government has not created anything like "The Project"; the closest initiative is the Genesis Mission of November 2025, which directs the Department of Energy and its national laboratories to build an AI platform for science (White House, 2025). That is a research program, not a national AGI lab. On China, Chinese open-weight models such as DeepSeek have stayed closer to the frontier than the essay's emphasis on US labs' secrets implied.

## 6. A few thoughts

**Why the numbers worked.** The essay's best predictions are the ones that depend on decisions to spend money: cluster size, capital spending, training compute. Once companies commit to building gigawatt data centers, these numbers become plans, not forecasts. The predictions that depend on the world responding, such as revenue, adoption and government action, have run slower. That pattern is familiar to anyone who works on infrastructure: building capacity is faster than changing how people use it.

**What is missing for a hydrologist.** The essay discusses power in detail, from natural gas to transformers, but it mentions cooling only in passing and does not mention water. A rough calculation shows why it should. A 10 GW campus, the essay's 2028 cluster, running all year uses about 88 TWh of electricity. With evaporative cooling at 2–3 liters per kWh, it would evaporate about 0.18–0.26 km³ of water a year on site, a continuous 6–8 m³/s, the flow of a sizable river. The power plants supplying it could consume as much again or more. These are my calculations, using the ranges summarized in my [post on AI's water and carbon footprints]({% post_url 2026-10-20-ai-water-carbon %}). Air-cooled or closed-loop sites would use far less on site. Either way, siting such clusters is a water-resources question as much as an energy one.

**Cautions.** The essay is a persuasive argument, not a peer-reviewed analysis, and it says so. Its trend lines are straight lines on a log scale, and such lines eventually bend. Its framing of AI as a race between the United States and China is a political choice that many researchers disagree with. Readers should also know that Aschenbrenner went on to found an investment fund focused on AI, also called Situational Awareness (Fortune, 2026), so he has a financial stake in how the AI build-out unfolds. Finally, this post grades only the parts that can be measured. The essay's main question, whether AI research itself can be automated, is still unanswered.

**Questions to think about**

1. The essay's best predictions were about decisions to spend money, and its weakest were about how fast people and institutions change. Is this a general rule for forecasting technology?
2. Measured on exponential trends, "on track" can still mean years of difference. How would you decide in 2027 whether the essay's AGI prediction was right?
3. If gigawatt-scale data centers become common, which hydrological information would you want before approving one in your region?

---

**한 줄 요약 (Korean summary).** OpenAI 출신의 Aschenbrenner는 2024년 6월에 낸 장문의 에세이에서 학습 연산량(연 0.5 OOM), 알고리즘 효율(연 0.5 OOM), 그리고 모델의 제약을 푸는 "언호블링"을 더해 2027년까지 AI 연구자 수준의 AGI가 등장할 가능성이 높다고 주장했다. 2026년 말 기준으로 연산 관련 수치는 대체로 맞았다: 최첨단 학습 연산량은 연 4.2배로 늘었고, 가장 큰 데이터센터는 그의 예측대로 약 1 GW에 이르렀으며, 2026년 빅테크 4개사의 설비투자는 그의 전망을 넘어섰다. 반면 AI 매출과 실제 업무 활용(미국 근로시간의 약 6%)은 예상보다 느렸고, 2028년 AI 전력 수요를 미국 전력의 20%로 본 전망은 공식 전망(데이터센터 전체 6.7–12%)보다 훨씬 높으며, AGI, 지능 폭발, 국가 주도 AGI 프로젝트 같은 핵심 주장은 아직 판단할 수 없다. 돈을 쓰는 결정에 달린 예측은 잘 맞고 사람과 제도의 변화에 달린 예측은 느렸다는 점, 그리고 그가 거의 다루지 않은 냉각수 문제(10 GW 단지면 현장에서만 초당 6–8톤 증발)는 물을 다루는 우리가 눈여겨볼 대목이다.

---

**References**

Aschenbrenner, L. (2024). _Situational Awareness: The Decade Ahead_. June 2024. [https://situational-awareness.ai/](https://situational-awareness.ai/)

Epoch AI (2025). Training compute growth is driven by larger clusters and longer training runs. 8 January 2025. [https://epoch.ai/data-insights/training-compute-decomposition](https://epoch.ai/data-insights/training-compute-decomposition)

Epoch AI (2026). Data insight on the compute in the largest AI data centers, estimates as of 28 October 2026. [https://epoch.ai/data-insights/largest-data-center-compute](https://epoch.ai/data-insights/largest-data-center-compute)

Fortune (2026). Report on Leopold Aschenbrenner's AI-focused investment fund. 5 March 2026. [https://fortune.com/2026/03/05/leopold-aschenbrenner-ai-hedge-fund-superintelligence-agi-power-companies-crypto-miners/](https://fortune.com/2026/03/05/leopold-aschenbrenner-ai-hedge-fund-superintelligence-agi-power-companies-crypto-miners/)

FRED Blog (2026). Does generative AI save time at work? Federal Reserve Bank of St. Louis, August 2026. [https://fred.stlouisfed.org/blog/2026/08/does-generative-ai-save-time-at-work/](https://fred.stlouisfed.org/blog/2026/08/does-generative-ai-save-time-at-work/)

Ho, A., Besiroglu, T., Erdil, E., Owen, D., Rahman, R., Guo, Z. C., Atkinson, D., Thompson, N., & Sevilla, J. (2024). Algorithmic progress in language models. _arXiv_, 2403.05812. [https://doi.org/10.48550/arXiv.2403.05812](https://doi.org/10.48550/arXiv.2403.05812)

Kwa, T., West, B., Becker, J., Deng, A., Garcia, K., Hasin, M., et al. (2025). Measuring AI ability to complete long software tasks. _arXiv_, 2503.14499. [https://doi.org/10.48550/arXiv.2503.14499](https://doi.org/10.48550/arXiv.2503.14499)

NVIDIA (2026). Financial results for the second quarter of fiscal 2027. [https://investor.nvidia.com/](https://investor.nvidia.com/)

OpenAI (2024). Learning to reason with LLMs. 12 September 2024. [https://openai.com/index/learning-to-reason-with-llms/](https://openai.com/index/learning-to-reason-with-llms/)

Shehabi, A., et al. (2024). _2024 United States Data Center Energy Usage Report_. Lawrence Berkeley National Laboratory. [https://doi.org/10.71468/P1WC7Q](https://doi.org/10.71468/P1WC7Q)

US Census Bureau (2026). AI use among businesses. May 2026. [https://census.gov/library/stories/2026/05/ai-use-businesses.html](https://census.gov/library/stories/2026/05/ai-use-businesses.html)

White House (2025). Launching the Genesis Mission. Executive Order 14363, 24 November 2025. [https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/](https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/)

Yahoo Finance (2026a). Report on the 2026 capital spending guidance of the largest cloud companies. [https://finance.yahoo.com/sectors/technology/articles/hyperscalers-hit-700-billion-2026-111243744.html](https://finance.yahoo.com/sectors/technology/articles/hyperscalers-hit-700-billion-2026-111243744.html)

Yahoo Finance (2026b). Report on AI capital spending and AI company revenue. [https://finance.yahoo.com/technology/ai/articles/trillion-dollar-ai-capex-gap-140007152.html](https://finance.yahoo.com/technology/ai/articles/trillion-dollar-ai-capex-gap-140007152.html)

_The figures are original. The Python scripts that produce them are available on GitHub: [Figure 1](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-05-sa-ooms.py) and [Figure 2](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-05-sa-scorecard.py)._
