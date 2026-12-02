---
layout: post
title: "What is one tonne of CO₂ worth? Unpacking the social cost of carbon"
date: 2026-12-03 00:15:00 +0900
description: "A new review by Rising, Moore and Howard explains how the social cost of carbon is calculated, why estimates differ so much, what recent research has added, and why nearly every estimate still points to stronger climate policy."
tags: social-cost-of-carbon climate-economics discounting climate-policy
categories: paper-highlights
related_posts: false
---

How much harm does one more tonne of carbon dioxide do? Economists answer with a single number, the **social cost of carbon (SCC)**: the present value, in dollars, of all the future damage caused by emitting one extra tonne today. Between 2013 and 2023, the US Environmental Protection Agency's central estimate rose from about US\\$62 to US\\$233 per tonne (both in 2025 dollars), almost four times higher. Then, in 2025, the US federal government stopped using it altogether.

A new review in _Nature Climate Change_ by James Rising, Frances Moore and Peter Howard explains where this number comes from, why it moves so much and what it can and cannot tell us (Rising et al., 2026). I wrote about one piece of the SCC, the cost of heat stress for workers, in an [earlier post]({% post_url 2026-10-26-heat-labour-carbon-cost %}). This review gives the bigger picture.

## 1. A short history

The idea goes back to the economist Arthur Pigou in the 1920s. When an activity harms people who are not part of the transaction, which economists call an externality, the government can correct it with a tax equal to the extra harm. For climate change, that harm per tonne is the SCC.

William Nordhaus produced the first estimate in 1992 by linking climate damages to a model of the economy and the climate. The United Kingdom was the first to use an SCC in policy, in 2002. The USA followed in 2008, after a court ruled that agencies could not ignore the benefits of reducing emissions in their cost–benefit analyses.

The US value has swung with politics. The first Trump administration counted only damages inside the USA and used higher discount rates (3–7% instead of 2.5–5%), which gave much lower values. The Biden administration reversed this, and in 2023 the EPA released new estimates based on recommendations from the National Academies. In 2025 the federal government dropped the SCC, citing too much uncertainty. The authors point out that this sets the value of cutting emissions to exactly zero, although the 2023 EPA analysis put the probability that the true value is above zero at about 95%.

The SCC is used elsewhere too: by up to 15 US states, by some universities for internal planning, by Canada, which adopted the 2023 EPA values, and by Germany and Switzerland, which calculate their own.

## 2. How the number is calculated

The calculation is a chain of models. Emissions change the climate, the climate causes damages, and damages reduce people's well-being. To get the SCC, modelers run the chain twice: once for a baseline future and once with one extra tonne of CO₂ in a given year. The difference in well-being between the two runs, added up across the world and over centuries and discounted back to today, is the SCC. Because the future is uncertain, this is repeated thousands of times, and the results are combined into a single value that accounts for how much society dislikes risk.

For a hydrologist, this will look familiar. It is an impulse response: add a pulse to the input, compare the output with and without it, and integrate the difference. The hard parts are what goes into the chain, and how the future is weighed.

## 3. Choices that are about ethics, not physics

Much of the disagreement about the SCC is not about the climate but about values.

**Discounting.** A dollar of damage in 2100 counts for less today, for two reasons. People in the future are expected to be richer, so a dollar matters less to them. And some economists also discount future well-being itself, simply because it is in the future (the "pure rate of time preference"). Values used for this second part range from 0 to 3% per year. Those who set it from market interest rates tend to use higher values; others argue that counting people less because they are born later is unfair. In a well-known survey, economists who publish on discounting supported a central value of 0.5%, and philosophers tend to recommend similar values. The choice matters a great deal: across typical rates, **each percentage point lower roughly doubles the SCC** (Figure 2b). Uncertainty about future growth also argues for discount rates that decline over time.

**Inequality.** The review describes two traditions. In the _market exchange_ view, a dollar of damage counts the same whether it falls on a rich or a poor person. In the _social choice_ view, a dollar lost by a poor household reduces well-being more than a dollar lost by a rich one, so damages in poor countries get more weight. Because climate damages fall heavily on poorer, hotter and more agriculture-dependent places, the social choice view gives much higher SCC values.

**Whose damages count.** A _domestic_ SCC counts only the damages inside one country. It is much smaller than the global SCC, and if every country used its own, the result would be free-riding and far more warming than is in anyone's interest. Even a self-interested country has reasons to go higher, because its own policy affects what other countries do.

## 4. What research has added

Recent work has pushed the SCC up. A synthesis of the literature found that, on average, each of the following structural improvements to the models changes the SCC by the amounts shown in Figure 1a: letting damages persist for years (for example, when disasters destroy infrastructure), using up-to-date climate science, adding tipping points, and recognizing that nature cannot simply be replaced by higher income. Including learning and adaptation lowers it. Weighting these choices by the full range of expert opinion gives a mean SCC of **US\\$346 per tonne** (2025 dollars).

![Two bar charts: average changes in the SCC from adding model features, and the share of total damages by type of impact](/assets/img/blog/2026-12-03-scc-drivers.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** (a) Average change in the SCC when a feature is added to the models, from a synthesis of studies cited in the review. The changes are not meant to be added together. (b) Estimated share of total damages from each type of impact, inferred from studies that cover different sets of impacts. Figure by Daeha Kim, drawn from values reported in Rising et al. (2026)._

Other broad lessons from the review:

- **Damages grow faster than warming.** Each extra degree does more harm than the one before. A tonne emitted on a high-emissions path costs about 50% more than on a path to 2°C.
- **Non-market damages are large.** Effects on health, mortality and ecosystems, which are not bought and sold, make up about 29% of damages, as much as market impacts on things like crops and energy (30%, Figure 1b).
- **The distribution has a heavy right tail.** Small but real probabilities of very damaging outcomes come from uncertain warming, long-tailed damages and the extra weight given to very poor outcomes.

Open questions remain. Models that assume damages persist can give damages ten times or more higher than models that do not, and the economic reasons for persistence are not well understood. How gradual climate change combines with local extremes, how shocks spread through trade and migration, and how tipping points in the climate and the economy interact are all active research areas. So is the treatment of deep uncertainty, where experts disagree about the odds themselves.

## 5. What it means for policy

The policy use is simple in principle: a measure that cuts emissions for less than the SCC per tonne makes society better off. Here the review's conclusion is strong. The IPCC found that measures costing less than US\\$100 per tonne could halve emissions by 2030, and most recent SCC estimates are well above that. The average carbon price in the world in 2025 was only about US\\$4 per tonne (in 2020 dollars), below even the most optimistic SCC estimates (Figure 2a). The authors conclude that practically every available estimate calls for stronger mitigation now.

![Bar chart comparing SCC estimates with a mitigation cost threshold and the average carbon price, and a curve showing how the SCC halves for each percentage-point increase in the discount rate](/assets/img/blog/2026-12-03-scc-numbers.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** (a) SCC estimates for one tonne of CO₂ (2025 US dollars) compared with two benchmarks marked with an asterisk: the cost below which, according to the IPCC, emissions could be halved by 2030, and the average global carbon price in 2025 (2020 US dollars). (b) An illustration of the review's rule of thumb that each percentage-point decrease in the discount rate roughly doubles the SCC; it is not the output of a model. Figure by Daeha Kim, drawn from values reported in Rising et al. (2026)._

The review also explains what the SCC is not for. It values small changes; the benefit of a large change, such as moving from a 2°C to a 1.5°C target, has to be calculated directly. Financial climate risk to particular assets is a different question. And countries without a tradition of cost–benefit analysis can instead set an emissions target and find the cheapest way to reach it. The authors also suggest that modelers report physical impacts, such as deaths caused by a pulse of emissions, alongside the dollar values, so readers can see how much of the number comes from ethical choices.

## 6. A few thoughts

Much of the SCC is water. Floods, droughts, crop losses, sea-level rise and the health effects of heat all pass through the hydrological cycle, and the damage functions inside these models rest on the kind of evidence hydrologists produce. The review's call for a better understanding of why damages persist, and how extremes and gradual change combine, is partly a call to our field.

The discussion of discounting is also familiar from water engineering. Dams, levees and water supply projects are judged by benefit–cost analysis with a discount rate, and the chosen rate often decides whether a project with long-lived benefits passes. The SCC makes the same trade-off between present and future visible at a planetary scale, and it shows that the rate is an ethical choice as much as a technical one.

A few cautions. This is a review, so its numbers come from other studies, several of them by the authors themselves, and the effects in Figure 1a come from one synthesis. The SCC is conditional on scenarios and modeling choices; the honest answer to "what is the SCC?" is a range, not a number. And the review is written by researchers who work on the SCC, so it is naturally a case for using it. Even so, its central point is hard to argue with: the uncertainty is wide, but almost all of it lies far above the carbon prices we actually pay.

**Questions to think about**

1. The US government in 2025 stopped using the SCC because of uncertainty. What is the difference between "the value is uncertain" and "the value is zero"?
2. Should damages to people born in 2100 count less than damages to people alive today? Which reasons for discounting do you find convincing?
3. Which hydrological processes would you most want to see represented better in the damage functions behind the SCC, and why?

---

**한 줄 요약 (Korean summary).** Rising 등(2026)은 이산화탄소 1톤을 추가로 배출할 때 전 세계에 미치는 미래 피해를 현재 가치로 환산한 탄소의 사회적 비용(SCC)이 어떻게 계산되고 정책에 쓰여 왔는지 종합했다. 미국 환경보호청의 추정치는 2013년 톤당 약 62달러에서 2023년 233달러(2025년 달러 기준)로 네 배 가까이 올랐지만, 2025년 미국 연방정부는 불확실성을 이유로 사용을 중단했다. 할인율(1%p 낮추면 SCC가 대략 두 배), 소득 불평등을 반영하는 방식, 국내 피해만 셀지 전 지구 피해를 셀지 같은 윤리적 선택이 추정치를 크게 바꾸며, 피해의 지속성, 최신 기후과학, 티핑 포인트를 반영한 최근 연구들은 SCC를 높이는 방향으로 작용해 전문가 의견을 종합한 평균은 톤당 346달러에 이른다. 추정치의 범위는 넓지만 2025년 세계 평균 탄소 가격(톤당 약 4달러)보다 모두 훨씬 높아, 저자들은 현재의 SCC 범위만으로도 더 강력한 감축 정책이 정당화된다고 결론짓는다.

---

**Reference**

Rising, J., Moore, F. C., & Howard, P. H. (2026). Unpacking the social cost of carbon. _Nature Climate Change_. Advance online publication. [https://doi.org/10.1038/s41558-026-02810-x](https://doi.org/10.1038/s41558-026-02810-x)

_The figures are original. The Python scripts that produce them are available on GitHub: [Figure 1](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-03-scc-drivers.py) and [Figure 2](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-03-scc-numbers.py)._
