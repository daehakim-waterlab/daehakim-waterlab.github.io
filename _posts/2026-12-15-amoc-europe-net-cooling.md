---
layout: post
title: "Will a weaker Atlantic overturning make Europe colder than before the industrial era? Mostly not, except at the Atlantic edge"
date: 2026-12-15 02:40:00 +0900
description: "Alastrué de Asenjo and Schaumann (2026) combine freshwater hosing with emissions scenarios in 72 Earth system simulations and ask how much AMOC weakening would cool each European country below its 1850–1899 temperature by 2100. Ireland, Britain and Iceland could get there at medium weakening; most of the continent would not."
tags: amoc ocean-circulation europe climate-models net-cooling decision-scaling
categories: paper-highlights
related_posts: false
---

In October I wrote about the Atlantic Meridional Overturning Circulation (AMOC): what the observations show, why the models may be too optimistic, and how fast a collapse would unfold ({% post_url 2026-10-19-amoc-diagnosis %}). One point there was left open. A weaker AMOC cools north-western Europe, but greenhouse gases keep warming it at the same time. Which of the two wins?

A new open-access paper in _Nature_ by Eduardo Alastrué de Asenjo (University of Hamburg and the Max Planck Institute for Meteorology) and Felix Schaumann (Hamburg and ETH Zurich) puts a number on that tug of war (Alastrué de Asenjo & Schaumann, 2026). Their headline is in the title: AMOC weakening is unlikely to cool large parts of Europe below pre-industrial temperatures this century. The fine print is just as important. Ireland, Britain and Iceland could get there at a weakening of roughly 35–50%, which is inside the range that recent studies expect.

## 1. Two forces pulling in opposite directions

Most of what we know about AMOC impacts comes from "freshwater hosing" experiments. Modelers pour extra fresh water into the North Atlantic, which makes the surface water lighter, so less of it sinks and the overturning weakens. Most of these experiments are run in a pre-industrial climate, with no greenhouse warming. That isolates the AMOC effect cleanly, but it exaggerates the cooling: in a cold pre-industrial world, a weaker AMOC lets sea ice spread far south, and the extra ice amplifies the cooling. In a warmer world there is less sea ice to spread.

The authors therefore ask a different question. Instead of "how much does Europe cool if the AMOC weakens by X%?", they ask "how much would the AMOC have to weaken for a given place to end up colder than it was in 1850–1899?". They call this the **net-cooling AMOC weakening**. They chose the pre-industrial baseline because a climate colder than anything modern European societies have experienced would be uncharted territory, whereas comparisons with today's climate only make sense if societies were already fully adapted to it.

## 2. Seventy-two simulations and a straight line

The new experiments use one Earth system model, MPI-ESM1.2-LR, whose pre-industrial AMOC (19.0 Sv at 26.5°N) and present-day strength agree with the RAPID observing array. The design crosses three emissions scenarios (SSP1-2.6, SSP2-4.5 and SSP3-7.0) with eight hosing settings: constant fluxes of −0.1, 0.1, 0.3 and 0.5 Sv, and fluxes that rise linearly to −0.2, 0.2, 0.6 and 1.0 Sv by 2100. Each combination was run three times, giving 72 simulations of 2015–2100. The fresh water is added around the coast of Greenland. The authors stress that these fluxes are not forecasts of Greenland melt, which will be smaller; they are a tool for steering the AMOC to a wide range of strengths. The negative fluxes, which strengthen the AMOC, are there only to give the regression points on both sides of zero.

To separate the AMOC effect from the warming trend, each hosing run is compared with the mean of the 50-member MPI Grand Ensemble for the same scenario. What is left is the temperature change caused by the _extra_ AMOC weakening. The relationship turns out to be a straight line, and almost the same line in all three scenarios: the European land mean cools by about **0.23 °C for every additional 10% of AMOC weakening** (0.12 °C per sverdrup). The cooling per 10% is largest in Iceland, Ireland, Britain and along the Atlantic coasts, and smallest over Central and Eastern Europe, as expected from how much each region "breathes" ocean air. The pattern is similar in winter and summer.

Other models are less gentle. Across the North Atlantic Hosing Model Intercomparison Project (NAHosMIP) and four other studies, an additional 50% weakening cools the European land mean by roughly 1 °C to 4 °C. MPI-ESM1.2-LR sits at the low end; CESM2 is by far the strongest.

![Panel a: cooling of the European land mean against additional AMOC weakening, with a line for MPI-ESM1.2-LR at 0.23 °C per 10% and a grey band for the range across models of about 1 to 4 °C at 50%. Panel b: an illustrative calculation in which an Atlantic coast with steep cooling crosses its pre-industrial temperature at 50% weakening, while a continental interior with gentle cooling never does.](/assets/img/blog/2026-12-15-amoc-net-cooling-logic.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** (a) Cooling of the European land mean caused by AMOC weakening beyond what a model projects anyway: 0.23 °C per 10% in MPI-ESM1.2-LR (red line), and roughly 1–4 °C for a 50% weakening across the models compared in the paper (grey band and bar). (b) The bookkeeping behind net-cooling AMOC weakening, drawn with illustrative numbers that are not from the paper: each place starts from its projected end-of-century warming at the weakening its model already projects (circle), then cools along its own slope. Figure by Daeha Kim, based on values reported in Alastrué de Asenjo & Schaumann (2026)._

## 3. How much weakening it takes

Because the line is straight and nearly scenario-independent, the threshold is simple arithmetic. For a given place and scenario:

$$W_{\text{net}} = W_{\text{proj}} + \frac{\Delta T_{\text{proj}}}{|\beta|}$$

Here $W_{\text{proj}}$ is the AMOC weakening (in %) that the model already projects for 2091–2100, $\Delta T_{\text{proj}}$ is the projected warming at that place relative to 1850–1899, and $\beta$ is its cooling per percent of extra weakening. In words: start from the weakening the model projects anyway, then add however much extra weakening it takes to cancel the projected warming. The more a place warms, and the less sensitive it is to the AMOC, the larger the threshold (Figure 1b).

In MPI-ESM1.2-LR this gives the following picture (Figure 2):

- **Low emissions (SSP1-2.6):** Ireland would cool below its pre-industrial temperature at about 35% weakening; Great Britain, Iceland and the Atlantic coasts of Iberia and France at 40–70%. Most of Central and Eastern Europe would not get there at any weakening, even a complete shutdown.
- **Medium emissions (SSP2-4.5):** parts of Ireland at about 55%; Britain, Iceland and the Atlantic coasts only at very high weakening; most of Europe not at risk this century.
- **High emissions (SSP3-7.0):** only Ireland and a few Atlantic coastlines, and only above 70%.

This looks paradoxical: the lowest-emission scenario has the most places at risk of net cooling, simply because there is less greenhouse warming to offset the AMOC cooling. The authors take care to say that this must not be read as an argument for higher emissions. Overall climate damages grow with warming, and the AMOC is weakening because of climate change in the first place.

![A chart of AMOC weakening from 0 to 100 percent. At the top, grey bars show published estimates of weakening by 2100: CMIP6 models under SSP2-4.5 at 32 plus or minus 37 percent, Bonan and colleagues at 18 to 43 percent, and Portmann and colleagues at 51 plus or minus 8 percent. Below, markers show the weakening needed for net cooling in MPI-ESM1.2-LR: Ireland about 35 percent under SSP1-2.6, about 55 percent under SSP2-4.5 and more than 70 percent under SSP3-7.0; Great Britain, Iceland and the Atlantic coasts of Iberia and France 40 to 70 percent under SSP1-2.6; most of Central and Eastern Europe never, even at 100 percent.](/assets/img/blog/2026-12-15-amoc-net-cooling-thresholds.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** Bottom: AMOC weakening by 2091–2100 at which places would fall below their 1850–1899 annual mean temperature in MPI-ESM1.2-LR, as reported in the text of Alastrué de Asenjo & Schaumann (2026). Top: published estimates of AMOC weakening by 2100, for context: the CMIP6 range under SSP2-4.5 and an observational constraint (Portmann et al., 2026), and a thermal-wind constraint (Bonan et al., 2025). Figure by Daeha Kim._

## 4. Models disagree on the cooling, less on the threshold

One model is not enough, so the authors extend the calculation to every CMIP6 model they could, using three tiers of evidence: direct regressions from simulations that combine hosing and emissions (MPI-ESM1.2-LR, CESM2 and a no-hosing GISS-E2-1-G ensemble whose AMOC happened to diverge between members), corrected regressions from the pre-industrial NAHosMIP runs, and statistical "synthetic" sensitivities for the rest.

The interesting result is that the thresholds agree better than the cooling rates do. Models that cool Europe strongly for each percent of weakening also tend to project more weakening in the first place, and the two effects partly cancel in the equation above. MPI-ESM1.2-LR and CESM2 differ strongly in both, yet their thresholds often differ by less than 20 percentage points. For Ireland under SSP1-2.6, the range between these two models spans about 15 percentage points and the full synthetic CMIP6 range about 40. Two CMIP6 models already show Ireland reaching net cooling before 2100 in their standard projections, at weakenings consistent with these estimates.

The country ranking holds across models: Ireland, the United Kingdom and Iceland face the highest risk, followed by the Atlantic coasts of Western Europe and Scandinavia. Northern Europe is where the models disagree most. For Norway under SSP1-2.6, CESM2 puts the threshold at about 60% weakening, while MPI-ESM1.2-LR finds no threshold at all, probably because of different Arctic warming and sea ice.

## 5. So how likely is 35–50%?

The paper deliberately takes no position on how much the AMOC will actually weaken. It maps the consequences of every possible weakening, so that planners can choose their own scenarios. Other studies fill in the other half of the picture, and they disagree. Under SSP2-4.5, CMIP6 models project 32 ± 37% by 2100. A thermal-wind constraint on the models points to a limited weakening of about 18–43% regardless of emissions (Bonan et al., 2025), while a statistical constraint based on many observed variables, which corrects a South Atlantic salinity bias, points to 51 ± 8% (Portmann et al., 2026). Ireland's threshold sits right in the middle of these numbers (Figure 2).

Hence the authors' cautious summary: there is little evidence of net cooling below 50% weakening, but adaptation planners should not exclude it at around 35% for some regions. It is not an abstract concern. The paper notes that Iceland recently classified AMOC weakening as a national security and existential risk.

## 6. What the paper does not say

- **Averages only.** The study looks at annual and seasonal mean temperatures. Cold extremes, changes in rainfall and storms are separate impact channels, so a region "not at risk of net cooling" can still be hurt by AMOC weakening.
- **End of the century only.** Some of the cooling may arrive later, through slow ocean adjustment and sea ice feedbacks, so temperatures could keep falling after 2100.
- **A straight line, extrapolated.** The simulations reach at most about 60% weakening, so the straight line is extrapolated beyond that, and it may bend at very high weakening.
- **The reference period matters.** Measured against today's climate (1991–2020) instead of 1850–1899, less weakening is needed to "cool" a place, because less warming has to be offset. The paper shows these results in its Extended Data.
- **Model spread is a hint, not a full uncertainty estimate**, as the authors themselves note. Few models have run hosing experiments alongside realistic emissions.

What I like most about the paper is the change of perspective. Rather than asking "what happens if the AMOC collapses?", it starts from a threshold that matters to people and works backwards to the size of the physical change that would cross it. That is the same logic as the bottom-up, decision-centric approach we use in water resources: find the conditions under which a reservoir or a supply system fails, then ask how plausible those conditions are.

**Questions to think about**

1. The threshold is lowest under the lowest-emission scenario. How would you explain this to a policymaker without it sounding like an argument against mitigation?
2. Why might models that project a stronger AMOC weakening also show a stronger cooling per percent of weakening, and what does that imply for using many models in impact studies?
3. Which water-resource decisions in your own region could be reframed from "what will the climate be?" to "what climate change would make this decision fail?"

---

**한 줄 요약 (Korean summary).** Alastrué de Asenjo와 Schaumann(2026)은 하나의 지구시스템모형(MPI-ESM1.2-LR)에서 세 가지 배출 시나리오와 여덟 가지 담수 유입(hosing) 조건을 결합한 72개 모의를 수행해, 대서양 자오선 역전순환(AMOC)이 10% 추가로 약해질 때마다 유럽 육지 평균기온이 약 0.23 °C씩 선형으로, 시나리오와 거의 무관하게 낮아진다는 것을 보였다. 이를 이용해 2091–2100년 기온이 산업화 이전(1850–1899년)보다 낮아지는 데 필요한 AMOC 약화 정도를 계산하면, 저배출 시나리오에서 아일랜드는 약 35%, 영국·아이슬란드·이베리아와 프랑스의 대서양 연안은 40–70%였지만 중부와 동부 유럽 대부분은 AMOC가 완전히 멈춰도 산업화 이전보다 추워지지 않았고, 온난화가 큰 고배출 시나리오에서는 그 문턱이 더 높아졌다. 모형마다 냉각 민감도는 50% 약화당 약 1–4 °C로 크게 달랐지만, 냉각 민감도가 큰 모형일수록 AMOC 약화도 크게 전망하는 상쇄 효과 때문에 순냉각 문턱은 모형 간에 비교적 잘 일치했다. 최근 연구들이 추정하는 금세기 말 AMOC 약화 범위(약 18–59%) 안에 아일랜드의 문턱이 들어 있으므로, 대부분의 유럽에는 해당하지 않더라도 대서양 연안 국가들은 적응 계획에서 순냉각 가능성을 배제해서는 안 된다는 것이 저자들의 결론이다.

---

**References**

Alastrué de Asenjo, E., & Schaumann, F. (2026). AMOC weakening unlikely to cool large parts of Europe in a warming climate. _Nature_, 660, 435–441. [https://doi.org/10.1038/s41586-026-11361-2](https://doi.org/10.1038/s41586-026-11361-2)

Bonan, D. B., Thompson, A. F., Schneider, T., Zanna, L., Armour, K. C., & Sun, S. (2025). Observational constraints imply limited future Atlantic meridional overturning circulation weakening. _Nature Geoscience_, 18, 479–487. [https://doi.org/10.1038/s41561-025-01709-0](https://doi.org/10.1038/s41561-025-01709-0)

Portmann, V., Swingedouw, D., Khattab, O., & Chavent, M. (2026). Observational constraints project a ~50% AMOC weakening by the end of this century. _Science Advances_, 12, eadx4298. [https://doi.org/10.1126/sciadv.adx4298](https://doi.org/10.1126/sciadv.adx4298)

_The figures are original. The Python scripts that produce them are available on GitHub: [Figure 1](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-15-amoc-net-cooling-logic.py) and [Figure 2](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-15-amoc-net-cooling-thresholds.py)._
