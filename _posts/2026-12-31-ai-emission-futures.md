---
layout: post
title: "Will AI Raise or Lower Our Emissions? Four Futures to 2040"
date: 2026-12-31 07:00:00 +0900
description: "A new study asks experts how AI could change energy use and runs the answers through a global energy model. The risks are much larger than the gains, and one of the largest effects comes not from data centers but from cheaper travel."
tags: AI climate-change emissions energy scenarios
categories: paper-highlights
related_posts: false
---

When people worry about AI and the climate, they usually picture a data center: a windowless building full of hot chips, pulling electricity from the grid day and night. That picture is real, and I have written about [its water and carbon footprint]({% post_url 2026-10-20-ai-water-carbon %}). But suppose AI also makes self-driving cars cheap. Then people travel more, perhaps in private cars instead of buses. None of that shows up on the data center's electricity bill.

A new paper in _Nature Climate Change_ tries to count both sides (Beath et al. 2026). It points out that the emission scenarios used in climate policy, including those behind the IPCC reports, usually say nothing about AI. Leaving it out does not make it neutral. It quietly assumes that AI makes no difference.

## 1. Footprint and side effects

The authors separate two kinds of effect.

- **Direct effects** come from running AI itself, mainly the electricity used by data centers. They always add to emissions, unless the power is clean.
- **Indirect effects** come from what AI changes in the rest of the economy. Some help, such as better control of power grids or faster discovery of battery materials. Some hurt, such as cheaper extraction of oil and gas.

One of the harmful effects has a long history. When something becomes more efficient, it becomes cheaper, and people use more of it. Economists call this the **rebound effect**. A more efficient car saves fuel per kilometer, but part of the saving is lost if people then drive further.

## 2. Asking the experts

There are no data on the world of 2040, so the team asked people who study AI and energy. In total, 17 experts took part in interviews, surveys or group discussions. In the surveys, each gave not only a best guess but also a low and a high value, and could revise the numbers after hearing the others. Ten completed the survey behind the final estimates.

![Left: expert estimates of AI electricity demand of 1,395 TWh in 2030 and 3,224 TWh in 2040. Right: expected changes in transport demand and in the costs of transport, renewables, carbon capture and nuclear power](/assets/img/blog/2026-12-31-expert-estimates.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** Middle (median) expert estimates of what AI could change. (a) Electricity demand from AI, with the International Energy Agency's range for all data centers in 2030 for comparison. (b) Changes by 2040 compared with a world without AI effects. The ranges around these values are wide. Figure by Daeha Kim, based on numbers in Beath et al. (2026)._

The middle estimate for AI's electricity demand is about 1,400 TWh in 2030 and 3,200 TWh in 2040 (Figure 1a). The 2030 value is a little above what the International Energy Agency expects for all data centers. Figure 1b shows the other side. AI could make solar, wind, nuclear and carbon capture cheaper, which helps. It could also cut the cost of passenger travel by 27%, and the experts expect travel to grow by 22%.

## 3. Four futures

The researchers combined these estimates into four stories and ran each through a global energy model called TIAM-Grantham. All are compared with the same baseline, a middle-of-the-road world with no AI effects, in which today's climate policies continue and keep improving at the same pace after 2030.

- **Climate-misaligned AI:** AI is powerful but weakly governed. Data centers partly run on their own fossil power, oil and gas get cheaper, and the helpful uses stay small.
- **AI race:** Countries and companies compete to grow fast. Both helpful and harmful effects are large.
- **AI flop:** AI turns out to be less important than promised.
- **Climate-aligned AI:** AI is just as powerful, but rules keep data centers efficient and limit rebounds, for example by favoring shared self-driving vehicles over private ones.

![Cumulative CO2 emissions compared with the baseline: plus 11.2% for climate-misaligned AI, plus 8.4% for the AI race, plus 0.5% for the AI flop and minus 1.4% for climate-aligned AI by 2040](/assets/img/blog/2026-12-31-four-futures.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** Change in cumulative global CO₂ emissions from energy and industry in four AI scenarios, compared with a baseline without AI effects. Figure by Daeha Kim, based on numbers in Beath et al. (2026)._

The result is lopsided (Figure 2). In the worst case, the world emits 11% more CO₂ between 2025 and 2040, an extra 54 billion tonnes. In the best case, it saves 1.4%, or about 7 billion tonnes. In the single year 2040, emissions in the worst case are 19% above the baseline.

For scale, the baseline alone would use up about 70% of the remaining carbon budget for keeping warming below 2°C by 2040 (the budget that gives an 83% chance). In the worst case, that share becomes about 78%.

## 4. It depends on the plug, and on the car

The team also tested the effects one at a time. Two results stand out.

**The source of the electricity matters, not just the amount.** If data centers draw on a grid that expands at the lowest cost, most of the new capacity is renewable, and the extra emissions are small even though demand is large. If instead they are supplied directly by fossil fuels, with high demand and no further climate policy progress after 2030, cumulative emissions rise by up to 6%.

**The largest indirect effect is travel.** When cheaper transport and the extra trips it encourages were added to a medium level of AI electricity from the grid, cumulative emissions rose by more than 6%. Since that much grid electricity adds little by itself, most of the increase comes from travel. The authors conclude that the indirect effects of AI may be larger than the direct ones, although they receive much less attention.

## 5. Why do other studies say the opposite?

You may have read that AI could cut emissions by billions of tonnes. That estimate exists too. The three studies below seem to disagree, but much of the difference comes from what each one chose to count.

| Study | What it counts | Result |
| --- | --- | --- |
| Stern et al. (2025) | Helpful uses in power, food and road vehicles, compared with data center emissions; no rebound effects | Saves 3.2–5.4 Gt CO₂e a year by 2035, against 0.4–1.6 Gt added by data centers |
| Alpine et al. (2026) | Productivity gains in both fossil fuels and renewables, across the whole economy | Adds 0.5–1.8 Gt CO₂ a year |
| Beath et al. (2026) | Data centers, transport (with rebound), fossil fuel extraction and clean technology costs | From 1.4% less to 11% more CO₂ by 2040 |

Stern and colleagues say clearly that they set out to measure the potential for savings, and left out rebound effects and uses of AI that raise emissions. Their number tells us what AI could do if it were aimed at the climate. The other two ask what happens when the same tools are available to everyone, including oil companies and commuters. These are answers to different questions, so they should not be averaged.

## 6. How far can we trust it?

The authors call their results exploratory, and there are good reasons to take that seriously.

- **Few experts, one model.** The final estimates rest on ten completed surveys and a single energy model. The spread for 2040 is very wide.
- **The scenarios have no probabilities.** The authors note that fast data center growth and the rollback of climate policy, especially in the United States, look more like the first two stories than the last. But they stop short of naming a most likely one.
- **Large effects are missing.** Economic growth, jobs, online shopping and AI-driven disinformation were discussed but not modeled. Any of them could be bigger than what was counted.
- **The lopsidedness partly reflects the choice of variables.** The authors say that emission increases outweigh reductions because of which effects they included and how much room each has to change emissions in the model. A different list could give a different balance.
- **Local effects disappear.** A global model with 15 regions cannot see whether a data center strains one town's grid, or its river.

## 7. What to take away

The gap between the best and worst cases with powerful AI is about 60 billion tonnes of CO₂, my own sum from the paper's numbers. The technology is strong in both. What differs is where the electricity comes from, what AI is used for, and whether anyone plans for the rebound. The authors suggest practical steps: carbon pricing, efficiency standards and clean power requirements for data centers, transport policies that expect cheaper travel, and better data from the companies that run the largest AI systems.

For those of us who use climate projections to study rivers and droughts, there is a quieter lesson. The scenarios we download are built on assumptions about society, and some of the largest changes under way are not yet in them. It is worth remembering this when we call a scenario "business as usual."

**Questions to think about**

1. If self-driving taxis halved the cost of travel in your city, how would your own trips change? Would you give up a bus or train ride?
2. Should a data center be allowed to build its own gas power plant if the local grid cannot supply it in time? Who should decide?
3. Think of one way AI saves energy in your field. What rebound could cancel part of that saving?

---

**한 줄 요약 (Korean summary).** Beath 등(2026)은 전문가들의 추정값을 전 지구 에너지 모형에 넣어 AI가 2040년까지 CO₂ 배출을 어떻게 바꿀지 네 가지 시나리오로 살펴보았다. 2025–2040년 누적 배출량은 AI 영향이 없는 경우보다 최대 11%(약 540억 톤) 늘거나 1.4%(약 70억 톤) 줄어, 위험이 이득보다 훨씬 컸다. 간접 효과 가운데 가장 큰 것은 이동 비용이 싸지면서 통행이 늘어나는 리바운드 효과로 데이터센터 전력의 영향보다 클 수 있으며, 데이터센터의 영향도 전기를 화석연료로 직접 공급하는지 전력망에서 공급하는지에 따라 크게 달랐다. 다만 전문가 10명의 설문과 하나의 모형에 근거한 탐색적 결과이며, 경제성장이나 고용 변화의 영향은 포함되지 않았다.

---

**References**

Alpine, W., Geldner, N., Alpine, H., & Chepeliev, M. G. (2026). AI-driven productivity gains enable more CO₂ emissions than they avoid in a global energy–economy model. _npj Climate Action_, 5, 71. [https://doi.org/10.1038/s44168-026-00411-0](https://doi.org/10.1038/s44168-026-00411-0)

Beath, H., Mittal, S., Gambhir, A., Barzin, S., Bistline, J., Coroamă, V. C., Creutzig, F., Kaack, L. H., Kamiya, G., Wilson, C., Rogelj, J., & Lamboll, R. D. (2026). Artificial intelligence drives divergent emission futures. _Nature Climate Change_. [https://doi.org/10.1038/s41558-026-02793-9](https://doi.org/10.1038/s41558-026-02793-9)

Stern, N., Romani, M., Pierfederici, R., Braun, M., Barraclough, D., Lingeswaran, S., Weirich-Benet, E., & Niemann, N. (2025). Green and intelligent: The role of AI in the climate transition. _npj Climate Action_, 4, 56. [https://doi.org/10.1038/s44168-025-00252-3](https://doi.org/10.1038/s44168-025-00252-3)

_Figures by Daeha Kim, drawn with an original script: [2026-12-31-ai-emission-futures.py](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-31-ai-emission-futures.py)._
