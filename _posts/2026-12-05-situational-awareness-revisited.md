---
layout: post
title: "Situational Awareness in 2024 and 2026: from counting OOMs to self-improving AI"
date: 2026-12-05 02:40:00 +0900
description: "Leopold Aschenbrenner's June 2024 essay predicted AGI by 2027 from trends in compute and algorithms. His fund's November 2026 investor letter says those trends held and are now bending upward. A comparison of the two, with the 2024 numbers checked against what has been measured since."
tags: artificial-intelligence scaling-laws forecasting data-centers
categories: notes
related_posts: false
---

_Updated 5 December 2026: this post first covered only the 2024 essay. It now compares the essay with the fund's November 2026 investor letter._

In June 2024, Leopold Aschenbrenner, who had worked on OpenAI's superalignment team, published a 165-page essay series called _Situational Awareness: The Decade Ahead_ (Aschenbrenner, 2024). Its claim was bold: artificial general intelligence (AGI), systems that can do the work of an AI researcher, is "strikingly plausible" by 2027, and superintelligence could follow within a few years.

A few months later he started an investment fund with the same name. On 24 November 2026, the fund sent its investors a 167-page letter, its fifth, which has been widely reported (Situational Awareness LP, 2026; CNBC, 2026). Much of it is about investments and the fund's own losses, which I leave aside. But its first part is a direct sequel to the essay: a self-assessment of the 2024 predictions and a new forecast for 2027.

So we now have the same author's forecast at two points in time, two and a half years apart. This post compares them and checks the 2024 numbers against independent data. I have written about the [scaling of AI compute]({% post_url 2026-10-29-ai-scaling-compute %}) and about [how fast AI demand might grow]({% post_url 2026-11-07-ai-demand-peak %}); this post uses many of the same sources.

## 1. The 2024 essay: count the orders of magnitude

Aschenbrenner tracked progress in **orders of magnitude (OOMs)**, factors of ten, of "effective compute," and added up three sources:

- **Physical compute.** The compute used to train frontier models had been growing about 0.5 OOM per year (roughly 3× per year), mainly because companies were spending much more.
- **Algorithmic efficiency.** Better methods let a model reach the same performance with less compute, also about 0.5 OOM per year.
- **"Unhobbling."** Removing obvious limits, for example letting models think for many thousands of tokens, use tools and work as agents, would add gains that do not show up in the compute numbers.

GPT-2 to GPT-4 was about 4.5–6 OOMs and took models from roughly preschool to smart-high-school level, in his analogy. He expected another 3–6 OOMs (best guess about 5) by the end of 2027, plus the step from chatbot to agent, which would bring "drop-in remote workers," including AI researchers. From there, millions of automated researchers could compress a decade of algorithmic progress into a year: an intelligence explosion.

The essay also projected a "trillion-dollar cluster": the largest training clusters growing about tenfold every two years, from about 1 gigawatt (GW) around 2026 to about 100 GW, more than 20% of US electricity production, by 2030. It argued that lab security and alignment were far behind, framed AI as a race with China, and predicted a US government AGI project by 2027–2028. The main risks he named were technical: the "data wall" of running out of human-written text, and the chance that unhobbling would not go as far as he expected.

## 2. How the 2024 numbers held up

The quantitative core has done well (Figure 1).

- **Training compute.** Epoch AI estimates that frontier training compute has grown about 4.2× per year since 2018, a little faster than he assumed (Epoch AI, 2025).
- **Algorithms.** The compute needed for a given level of language-model performance halves about every eight months, about 2.8× per year (Ho et al., 2024). This is close to his number but not an independent test, because it covers 2012–2023, the period he extrapolated from.
- **Clusters.** His table put the largest cluster at about one million H100-equivalent chips and 1 GW around 2026. Epoch AI's estimates in October 2026 put the two largest sites at about 1 GW each, and xAI's Colossus 2 was projected at about 1.4 million H100-equivalents (Epoch AI, 2026).
- **Unhobbling.** Three months after the essay, OpenAI released o1, the first widely used reasoning model (OpenAI, 2024). The length of software tasks that AI agents can complete half of the time has since doubled every few months (Kwa et al., 2025). The data wall played out roughly as he described: bigger pretraining paid off less than before, and labs turned to reinforcement learning.

Combining the measured rates for compute and algorithms gives about 4.3 OOMs over 2023–2027, inside his range but a little below his best guess. That is my extrapolation, not a measurement.

![Two panels: cumulative effective compute since GPT-4 under the essay's assumptions and under measured trend rates, and the largest training cluster projected by the essay compared with Epoch AI estimates](/assets/img/blog/2026-12-05-sa-ooms.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** (a) Effective compute above GPT-4 (2023) in orders of magnitude: the essay's best guess and range, and the measured rates for training compute (4.2× per year) and algorithmic efficiency (2.8× per year) extrapolated to 2027. (b) The largest training cluster in H100-equivalent chips: the essay's projection with its power estimates, and Epoch AI's estimates for mid-2024 and 2026. Figure by Daeha Kim, drawn from Aschenbrenner (2024), Epoch AI (2025, 2026) and Ho et al. (2024)._

The money moved even faster. The essay projected about US\\$500 billion of AI investment worldwide in 2026; the four largest US cloud companies alone guided to about US\\$725–750 billion of capital spending (secondary reports of company guidance; Yahoo Finance, 2026a). Revenue was slower. The essay's milestone was one company earning US\\$100 billion a year from AI by about mid-2026; the letter itself now calls this "a bit too bullish," while noting that the combined revenue run rate of OpenAI and Anthropic has grown about 4.6× a year since 2024.

Use and power are where the essay looks furthest off. AI assisted about 6.3% of US work hours in the second quarter of 2026 (FRED Blog, 2026), and about one in five US businesses used it to produce goods or services (US Census Bureau, 2026). The essay expected AI to need about 20% of US electricity by 2028; the US Department of Energy's report projects 6.7–12% for all data centers (Shehabi et al., 2024).

![Dot chart showing the ratio of observed or officially projected values to the essay's numbers for compute growth, algorithmic efficiency, cluster size, investment and power](/assets/img/blog/2026-12-05-sa-scorecard.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** Ratio of the values measured by 2026 (blue), or officially projected (grey), to the numbers in the essay. A value of 1 means the essay was right. The investment figure compares the essay's worldwide AI investment with the capital spending of only four companies, much but not all of it for AI. *The algorithmic estimate covers 2012–2023 and is not independent of the essay. Figure by Daeha Kim, drawn from Aschenbrenner (2024), Epoch AI (2025, 2026), Ho et al. (2024), press reports of company guidance and Shehabi et al. (2024)._

## 3. The 2026 letter: the lines are bending upward

The letter's opening claim is that the straight lines held, and are now bending upward. Over the past five years, it says, effective compute grew about 10× a year, roughly 3× from hardware and 3× from algorithms, which matches the essay's 0.5 + 0.5 OOM. What is new is that the algorithmic line is accelerating, because AI models are now doing much of the work of AI research. This is the start of **recursive self-improvement (RSI)**, the intelligence explosion of the essay's second chapter.

The evidence it offers comes mostly from inside the labs, especially Anthropic, which disclosed more in its IPO filing:

- At Anthropic, agents were logging about 19 hours of work for every hour a human researcher worked by late August 2026, up from about 0.2 in February. OpenAI reported a similar pattern.
- Code shipped per researcher, flat for years, is said to be more than 45 times its 2024 level.
- METR, an external evaluator with access to Anthropic's internal data, is quoted as estimating that Anthropic was improving its models on well-specified tasks at about twice its earlier rate, with most of the acceleration due to AI.
- Researchers' own estimates of their speedup are much larger, but the letter notes that METR considers such self-assessments overestimates.

From this, the letter estimates that overall AI progress is now running at 1.5–2 times its 2024–25 pace, up from about 5% faster in late 2025. Its central forecast is that 2027 will bring "three years of AI progress in one," with a modeled range of roughly 1.5–6 years, and a pace of perhaps 5–10 times by the end of 2027 (Figure 3a). It calls superhuman automated AI researchers by the end of 2027 "highly plausible" and expects superintelligence in 2028. The main brake it identifies is compute for experiments: AI can write fifty times more code, but the labs can run only about twice as many experiments.

## 4. Virtual departments and a trillion dollars

The letter describes the next step as a shift from the "virtual intern," a single agent that works while you watch, to the "virtual department": hundreds of agents working for days or weeks under manager agents. It says such systems are already running inside the labs and expects them to spread to other knowledge work in 2027, following a pattern in which mathematics leads coding by six to nine months and coding leads other white-collar work by a year or more.

On money, the forecast grows by an order of magnitude. In 2024, the essay's milestone was US\\$100 billion for one company. In 2026, the letter reports that Anthropic's revenue run rate rose from about US\\$1 billion at the start of 2025 to US\\$81 billion in October 2026, and forecasts that the leading labs together will exceed **US\\$1 trillion** of annualized revenue by the end of 2027, with anything from US\\$0.5 trillion to several trillion plausible (Figure 3b). By its account, the market expects US\\$120–200 billion for Anthropic.

![Two panels: the letter's estimates of the pace of AI progress relative to the 2024-25 baseline, and AI lab revenue run rates with the essay's milestone and the letter's forecast](/assets/img/blog/2026-12-05-sa-letter.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 3.** (a) The letter's estimates of the pace of overall AI progress relative to 2024–25, including its forecast for 2027, and the METR estimate it quotes for one lab. (b) Revenue run rates reported in the essay and the letter, the essay's 2026 milestone, and the letter's forecast for the end of 2027, compared with the market view it cites. All values are as stated by the author; the ranges are his. Figure by Daeha Kim, drawn from Aschenbrenner (2024) and Situational Awareness LP (2026)._

The most interesting argument, for me, is about adoption. The letter says **diffusion is overrated and intensification is underrated**. The average large company spends less than 0.1% of its operating costs on AI, and early adopters about 1%. The fund says it spends more than 10%, and at the labs, model use is said to be a majority of operating costs. The path to a trillion dollars, it argues, does not need everyone to adopt AI; it needs a relatively small number of heavy users running swarms of agents. If 50,000 people, about 0.03% of the US workforce, used AI the way it believes a typical Anthropic researcher does, about two million dollars of model use a month, that alone would be a trillion dollars a year.

## 5. The risk has moved from technical to political

In 2024, the risk to the forecast was technical: would scaling continue? The letter says the risk is now political. Very capable models raise the chance of a serious accident or misuse, followed by a crackdown: anything from state regulation to intermittent pauses, which it sees as the most likely path, or a total shutdown, to which it tentatively gives about 10%. It also discusses the backlash against data centers, including proposals in Texas to pause new permits until data centers pay for their own power and use closed-loop water systems. The letter considers these costs manageable compared with the cost of the chips.

## 6. Side by side

| | 2024 essay | 2026 letter |
|---|---|---|
| Engine | Scaling compute and algorithms, ~1 OOM a year | AI now accelerating algorithmic progress |
| Main claim | AGI (automated AI researcher) by 2027 | Superhuman AI researchers by end-2027; superintelligence 2028 |
| Pace | Trend pace until AGI | 1.5–2× now; ~3× in 2027 |
| Revenue | US\\$100B for one company by ~2026 | Over US\\$1T for the labs by end-2027 |
| Adoption | Agents onboarded like new hires | Intensification by heavy users, not broad diffusion |
| Main risk | Data wall, technical limits | Accidents, regulation and backlash |
| Main bottleneck | Power, chips | Compute for experiments, then power and chips |

The timeline has not moved; if anything, it is firmer. What changed is the mechanism. In 2024 the argument was to trust the straight lines. In 2026 it is that the lines are about to curve, because AI is now part of the process that produces it.

## 7. A few thoughts

**Who is writing, and why.** The essay was written by a former researcher; the letter is written by a fund manager to his investors. The letter says the fund's value grew about tenfold in the first half of 2026, then fell 67% in July after AI stocks dropped, and that its largest private position is Anthropic. It also discloses a family tie to Anthropic's leadership. None of this makes the arguments wrong, but readers should keep it in mind, especially since much of the evidence comes from Anthropic.

**The evidence is harder to check.** The 2024 essay rested on public trends that anyone can verify, and those mostly held. The 2026 letter rests largely on numbers reported by the labs themselves: agent hours, code shipped, internal surveys and unlabeled plots. Some may be very informative; few can be checked from outside. The letter also cites recent AI results in mathematics as evidence, which I have not been able to verify. The one external estimate it quotes, METR's, is the most valuable piece, and also the most modest: about a doubling, at one lab, on well-specified tasks.

**Diffusion versus intensification.** In my [demand post]({% post_url 2026-11-07-ai-demand-peak %}), I argued that AI is spreading wide but shallow, with about 6% of work hours assisted. The letter accepts that picture and argues that it does not matter: revenue and progress can come from a few very heavy users. This is the real disagreement, and it is testable. If the labs pass a trillion dollars of revenue by the end of 2027 while most workplaces still use AI lightly, the letter will have been right about something important.

**Water is still missing.** The 2024 essay discussed power in detail but did not mention water. The 2026 letter mentions it once, as a cost that moratorium proposals would impose. A rough calculation shows why it deserves more. A 10 GW campus, the essay's 2028 cluster, running all year uses about 88 TWh of electricity. With evaporative cooling at 2–3 liters per kWh, it would evaporate about 0.18–0.26 km³ of water a year on site, a continuous 6–8 m³/s, the flow of a sizable river, and the power plants supplying it could consume as much again or more. These are my calculations, using the ranges summarized in my [post on AI's water and carbon footprints]({% post_url 2026-10-20-ai-water-carbon %}). Closed-loop and air-cooled designs use far less water on site, which is exactly why local communities are starting to ask for them.

**What to watch in 2027.** The letter itself concedes that either it or the market will look foolish in a year. Its forecasts are specific enough to check: lab revenue run rates, external measurements such as METR's, and whether "virtual departments" appear outside the labs. I plan to come back to them.

**Questions to think about**

1. The 2024 essay's best predictions were about decisions to spend money, and its weakest were about how fast people and institutions change. Does the 2026 letter's "intensification" argument avoid that weakness, or repeat it?
2. Most of the letter's evidence for accelerating progress comes from the labs themselves. What kind of independent measurement would convince you?
3. If gigawatt-scale data centers become common, which hydrological information would you want before approving one in your region?

---

**한 줄 요약 (Korean summary).** Aschenbrenner(2024)는 학습 연산량과 알고리즘 효율이 각각 해마다 약 0.5 OOM(약 3배)씩 늘어난다는 추세를 근거로, 2027년까지 AI 연구자 수준의 AGI가 나올 가능성이 높다고 주장했고, 2026년 말까지 연산량, 최대 클러스터 규모(약 1 GW), 투자 규모는 대체로 그 예측대로이거나 더 빨랐지만 매출, 실제 업무 활용(미국 근로시간의 약 6%), 전력 전망은 예측보다 느리거나 낮았다. 그가 세운 펀드의 2026년 11월 투자자 서한(Situational Awareness LP, 2026)은 이 추세가 이제 위로 휘기 시작했다고 보는데, AI가 AI 연구를 가속하는 재귀적 자기개선이 시작되어 현재 진보 속도가 2024–25년의 1.5–2배이며 2027년에는 "1년에 3년치" 진보가 일어나고 선두 AI 연구소들의 연환산 매출이 1조 달러를 넘을 것이라고 전망한다. 2024년 에세이가 누구나 검증할 수 있는 공개 추세에 기댔다면 2026년 서한은 주로 연구소 내부 수치에 기대고, 필자가 투자자에게 쓴 글이며 주요 투자처와 이해관계가 있다는 점도 감안해야 한다. 두 문서 모두 데이터센터의 물 문제는 거의 다루지 않는데, 10 GW 단지라면 증발 냉각만으로 초당 6–8 m³의 물이 필요하다는 점에서 수문학이 함께 고민해야 할 대목이다.

---

**References**

Aschenbrenner, L. (2024). _Situational Awareness: The Decade Ahead_. June 2024. [https://situational-awareness.ai/](https://situational-awareness.ai/)

CNBC (2026). Report on Situational Awareness and Leopold Aschenbrenner's new AI bets. 16 November 2026. [https://www.cnbc.com/2026/11/16/situational-awareness-aschenbrenner-new-ai-bets.html](https://www.cnbc.com/2026/11/16/situational-awareness-aschenbrenner-new-ai-bets.html)

Epoch AI (2025). Training compute growth is driven by larger clusters and longer training runs. 8 January 2025. [https://epoch.ai/data-insights/training-compute-decomposition](https://epoch.ai/data-insights/training-compute-decomposition)

Epoch AI (2026). Data insight on the compute in the largest AI data centers, estimates as of 28 October 2026. [https://epoch.ai/data-insights/largest-data-center-compute](https://epoch.ai/data-insights/largest-data-center-compute)

FRED Blog (2026). Does generative AI save time at work? Federal Reserve Bank of St. Louis, August 2026. [https://fred.stlouisfed.org/blog/2026/08/does-generative-ai-save-time-at-work/](https://fred.stlouisfed.org/blog/2026/08/does-generative-ai-save-time-at-work/)

Ho, A., Besiroglu, T., Erdil, E., Owen, D., Rahman, R., Guo, Z. C., Atkinson, D., Thompson, N., & Sevilla, J. (2024). Algorithmic progress in language models. _arXiv_, 2403.05812. [https://doi.org/10.48550/arXiv.2403.05812](https://doi.org/10.48550/arXiv.2403.05812)

Kwa, T., West, B., Becker, J., Deng, A., Garcia, K., Hasin, M., et al. (2025). Measuring AI ability to complete long software tasks. _arXiv_, 2503.14499. [https://doi.org/10.48550/arXiv.2503.14499](https://doi.org/10.48550/arXiv.2503.14499)

OpenAI (2024). Learning to reason with LLMs. 12 September 2024. [https://openai.com/index/learning-to-reason-with-llms/](https://openai.com/index/learning-to-reason-with-llms/)

Shehabi, A., et al. (2024). _2024 United States Data Center Energy Usage Report_. Lawrence Berkeley National Laboratory. [https://doi.org/10.71468/P1WC7Q](https://doi.org/10.71468/P1WC7Q)

Situational Awareness LP (2026). _Letter 5, Q3 2026_. Investor letter, San Francisco, 24 November 2026.

US Census Bureau (2026). AI use among businesses. May 2026. [https://census.gov/library/stories/2026/05/ai-use-businesses.html](https://census.gov/library/stories/2026/05/ai-use-businesses.html)

Yahoo Finance (2026a). Report on the 2026 capital spending guidance of the largest cloud companies. [https://finance.yahoo.com/sectors/technology/articles/hyperscalers-hit-700-billion-2026-111243744.html](https://finance.yahoo.com/sectors/technology/articles/hyperscalers-hit-700-billion-2026-111243744.html)

_The figures are original. The Python scripts that produce them are available on GitHub: [Figure 1](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-05-sa-ooms.py), [Figure 2](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-05-sa-scorecard.py) and [Figure 3](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-05-sa-letter.py)._
