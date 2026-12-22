---
layout: post
title: "Thinner forests, more water? Not at the tap, says fourteen years of California data"
date: 2026-12-22 12:00:00 +0900
description: "Chung et al. (2026) follow the chain from forest thinning and wildfire to streamflow and to the water actually diverted for people across California's watersheds in 2011–2024, and find that it breaks twice: once in the hydrology and once in water-rights governance and infrastructure."
tags: forest-thinning wildfire evapotranspiration water-rights drought california nature-based-solutions
categories: paper-highlights
related_posts: false
---

A familiar argument in forest hydrology goes like this. A century of fire suppression has left the forests of the western United States overcrowded. Dense stands burn more severely, and they also use a lot of water: more trees and more leaves mean more evapotranspiration (ET) and less streamflow. Thin the forest, and you reduce both the fire risk and the ET, so more water reaches the rivers and, eventually, the people who depend on them. Plot and small-catchment studies support the middle of this chain: reducing stand density lowers ET and increases runoff (del Campo et al., 2022).

The last link, from more streamflow to more water actually used, has mostly been assumed. A new open-access paper in _Nature Communications_ by Min Gon Chung (University of Colorado Boulder) and colleagues from UC Merced, UC Irvine and Sun Yat-sen University tests the whole chain across California, using fourteen years of records that span two major droughts (Chung et al., 2026). Their answer is in the title: forest thinning and wildfire did not increase surface-water diversions.

## 1. Why California, and what was measured

California is a hard test for any water-supply argument. Forests cover 33% of the state but supply 71% of its drinking water. Surface water is allocated by water rights under the "first in time, first in right" doctrine: in a shortage, junior rights holders must stop diverting before senior ones, and the system is over-allocated. Two large projects, the State Water Project and the Central Valley Project, move water from the northern mountains to farms and cities in the south.

The authors combined several statewide datasets at the scale of 8-digit hydrologic unit (HUC8) watersheds, for water years 2011–2024:

- **Diversions:** monthly records from 12,974 diversion points that rights holders must report to the state, split into consumptive uses (irrigation, domestic and municipal) and hydropower, which returns the water to the channel after it passes through turbines.
- **Forest thinning:** treatments recorded by the US Forest Service and CAL FIRE that removed more than half of the basal area, accumulated over a 10-year rolling window as a percentage of watershed area.
- **Wildfire:** medium- and high-severity burns larger than about 2 km², treated the same way.
- **Water balance:** satellite ET from the OpenET ensemble, gridded precipitation and snow water equivalent (SWE), and groundwater levels from more than 19,000 monitoring wells.
- **Infrastructure and demand:** reservoir capacity, transfer infrastructure, population density, income and elevation.

Separately, they used 31 minimally disturbed reference catchments with USGS stream gauges and no upstream dams to ask whether thinning or fire changed runoff efficiency, measured as streamflow divided by precipitation (Q/PPT) relative to each site's normal value for that month. Random-forest models with conditional permutation importance were used to rank the predictors of diversions, separately for forested and non-forested watersheds and for drought and non-drought years.

Between 2011 and 2024, hydropower diversions averaged 65 billion m³ per year, about twice the 34 billion m³ of consumptive diversions. Forested watersheds supplied 83% of the hydropower diversions but only 23% of the consumptive ones; the rest came from the lowland Central Valley.

## 2. Droughts cut diversions, not evapotranspiration

The two droughts of 2012–2015 and 2020–2022 show the basic pattern (Figure 1). Precipitation fell by 40–60%. Diversions fell by 33–60%. But ET stayed within ±8% of its non-drought level, and in forested watersheds during the first drought it even rose by 8%. The forests kept transpiring, drawing on water stored deep in the soil and root zone, while the annual water balance (precipitation minus ET) in forested watersheds swung from +627 and +483 mm in the preceding wet periods to −56 and −114 mm.

![Two bar charts comparing the change during the 2012–2015 and 2020–2022 droughts relative to the preceding non-drought periods. Forested watersheds: hydropower diversion −48% and −51%, consumptive diversion −40% and −33%, precipitation −46% and −47%, evapotranspiration +8% and −1%. Non-forested watersheds: hydropower diversion −60% and −53%, consumptive diversion −52% and −53%, precipitation −60% and −40%, evapotranspiration −5% and −3%.](/assets/img/blog/2026-12-22-diversion-drought-response.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** Change in diversions, precipitation and evapotranspiration during California's two recent droughts, relative to the preceding non-drought period, in forested and non-forested watersheds. Figure by Daeha Kim, based on values reported in Chung et al. (2026)._

Diversions did not fall simply because there was less water. Both droughts brought state-ordered curtailments. In May 2014 the state told 8,551 junior rights holders in the Sacramento and San Joaquin watersheds that no water was available for them; in June 2015 curtailment reached 276 senior (pre-1914) rights. In August 2021 an order covered about 17,000 rights and claims in the Sacramento–San Joaquin Delta watershed, and it was not lifted until April 2023. Where surface water was cut off, agricultural users turned to groundwater: in non-forested watersheds, the mean groundwater level fell from 58 m in 2013 to 42 m in 2021.

## 3. Break 1: thinning did not show up in streamflow

In the reference catchments, thinning had no positive association with runoff efficiency at any thinning level, in either drought or non-drought years. The likely reason is scale. Each treatment was intense, removing more than half of the basal area, but thinned land covered only 0–15% of any watershed. Paired-catchment experiments typically detect a change in annual water yield only once roughly 20% of a catchment is treated (Stednick, 1996). Below that, the processes that offset the gain at fine scales win: the remaining trees transpire more, more water evaporates from the soil in the opened gaps, and some water percolates deep instead of reaching the stream.

Wildfire behaved differently. In non-drought years, catchments where medium- or high-severity fire had burned 9–22% of the area showed higher runoff efficiency, peaking at a Q/PPT anomaly of +0.55 (95% confidence interval 0.30–0.79) at about 16% burned. Below 9% and above 22% the effect was not distinguishable from zero, and during droughts it disappeared entirely: when there is little rain, there is little extra runoff to gain.

## 4. Break 2: more streamflow did not become more diversion

To test the last link, the authors computed the ratio of diversion to streamflow (D/Q) at 201 forested catchments with diversion records (Figure 2). If diversions simply followed water availability, the ratio would stay constant. It did not. During both droughts the share of streamflow diverted rose or held steady, because streamflow shrank while demand under existing water rights was inelastic and the transfer projects kept operating. After the second drought, in 2023–2024, the ratio dropped to its lowest value of the whole record, even though streamflow was plentiful. The Delta-wide curtailment order was still in force until April 2023, and physical infrastructure limits capped diversion below what the rivers carried.

![Line chart of the diversion-to-streamflow ratio across five periods. Hydropower: 0.594 before the first drought, 0.616 during 2012–2015, 0.559 in 2016–2019, 0.547 during 2020–2022 and 0.460 in 2023–2024. Consumptive: 0.211, 0.280, 0.234, 0.250 and 0.180. Both are lowest after the second drought.](/assets/img/blog/2026-12-22-diversion-streamflow-ratio.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** Mean diversion-to-streamflow ratio (D/Q) in forested catchments with diversion records, for consumptive and hydropower diversions, across the five periods of 2011–2024; drought periods are shaded. Figure by Daeha Kim, based on values reported in Chung et al. (2026)._

The statistical models tell the same story. In forested watersheds, a hydroclimatic predictor (precipitation, SWE or ET) ranked first or second in every model; thinning ranked fourth at best, and for consumptive use in non-drought years it ranked tenth with almost no importance. Wildfire ranked first for hydropower diversion during drought, but its partial dependence was flat, and its importance collapsed to near zero once watersheds connected to the State Water Project or the Central Valley Project were removed. The authors read this as fires and transfer infrastructure happening to occur in the same places, not as fire producing more usable water. For consumptive use, wildfire was, if anything, associated with _less_ diversion during drought, consistent with fire damage to diversion works.

Non-forested watersheds were governed by demand rather than supply. Population density was the top predictor of hydropower diversion, probably because power plants sit near population centers. For consumptive diversion during drought, ET ranked first, but this ET reflected irrigated agriculture kept alive by groundwater pumping after surface supplies were curtailed, not water released by forests.

## 5. The future depends on snow, not saws

Using an automated machine-learning model trained on the historical record and driven by CMIP5 and CMIP6 projections to 2051–2070, the authors project that hydropower diversions in forested watersheds will fall by 8% (CMIP5) or 2% (CMIP6), concentrated in the Sacramento and San Joaquin watersheds that supply 84% of the state's hydropower diversions. Statewide SWE is projected to decline by 38% and 26%. Consumptive diversions change little in total (+4% and +1%), but this hides strong regional contrasts: +39% to +49% in the Tulare–Buena Vista Lakes watershed, where precipitation is projected to rise more than ET, and declines of 16% in the Sacramento watershed and 25% in Southern California Coastal under CMIP6, where ET outpaces precipitation or snow loss is largest.

## 6. What this means

The paper does not say that thinning is useless. It explicitly leaves the value of thinning for wildfire risk reduction and forest health untouched. What it says is that water-yield benefits cannot be taken for granted, and it splits the problem into two separate gaps that need separate fixes:

- **A hydrological gap.** At the extent actually treated, thinning does not produce a detectable change in streamflow. Fixing this means treating larger fractions of watersheds, or testing the benefit at smaller project scales (the authors suggest HUC12 or smaller), where treatments occupy a larger share of the area.
- **An institutional gap.** Even where extra streamflow appears, as after fires in wet years, water rights, curtailment orders and infrastructure decide whether it reaches users. Fixing this is a governance question, not a forestry one.

The authors expect the same gap wherever nature-based treatments cover a small share of a watershed and water is allocated by legal priority, naming the Murray–Darling, Ebro, Colorado and Yellow River basins. I would add that the lesson travels to Korea as well, where forests are often described as "green dams". Whether forest management changes the water that reaches a reservoir, and whether that water then reaches a user, are two different questions that need to be measured separately.

This also connects to two recent posts. Wildfire hotspots follow wet-to-dry swings in moisture ({% post_url 2026-12-14-wet-dry-transitions-wildfire %}), and evapotranspiration can matter more than carbon or albedo in judging what land management does to the climate ({% post_url 2026-12-17-albedo-natural-climate-solutions %}). Here, too, ET is central, but the step from less ET to more water in someone's tap turns out to be the weakest link.

## 7. Limitations

- **Small treated area.** Thinning covered at most 15% of a watershed, so the null result applies to that range and does not contradict plot and small-catchment studies with larger treated fractions.
- **Governance not in the models.** Curtailment orders are discrete, patchy legal actions that could not enter the random-forest models as predictors; the D/Q analysis covers this only in part.
- **Transfers.** The inflow calculation does not fully separate local water from water imported through the State Water Project and the Central Valley Project.
- **No pumping data.** Monthly groundwater withdrawals were not available, so groundwater substitution is inferred from falling water levels rather than measured directly.
- **Satellite ET in forests.** OpenET is known to overestimate ET in western evergreen forests. Because the analysis relies on rankings and changes over time rather than absolute values, the authors argue that a roughly uniform bias does not affect the conclusions.

**Questions to think about**

1. If thinning has to cover more than about 20% of a watershed before streamflow responds, who should pay for treatments at that scale, and who would own the extra water?
2. During the droughts, the share of streamflow diverted rose. What does this imply for environmental flows in dry years?
3. If a forest-management project in Korea claimed to increase water supply, what would you need to measure to check both the hydrological and the institutional link?

---

**한 줄 요약 (Korean summary).** Chung 등(2026)은 2011–2024년 캘리포니아의 1만 2,974개 취수 지점의 월별 취수 기록과 위성 증발산, 숲 솎아베기(간벌)와 산불 기록, 관측 유량을 결합해 "간벌·산불 → 증발산 감소 → 하천유량 증가 → 취수 증가"라는 가정이 유역 규모에서 성립하는지 검증했다. 두 차례 대가뭄 동안 강수량은 40–60% 줄고 취수량은 33–60% 감소했지만 증발산은 평년 대비 ±8% 이내로 거의 변하지 않았으며, 간벌 면적이 유역의 0–15%에 그쳐 유량 증가가 나타나지 않았고 산불은 평년에 9–22%가 탔을 때만 유출 효율을 높였다. 늘어난 유량도 수리권 체계의 취수 제한 명령과 기반시설의 한계 때문에 취수 증가로 이어지지 않아, 가뭄 직후인 2023–2024년에는 유량이 충분했는데도 유량 대비 취수 비율이 가장 낮았다. 간벌의 산불 저감 가치와는 별개로, 숲 관리로 물 공급을 늘린다는 주장은 수문학적 연결과 제도·기반시설의 연결을 각각 따로 검증해야 한다는 것이 이 연구의 결론이다.

---

**References**

Chung, M. G., Goulden, M. L., Guo, H., Safeeq, M., Cui, G., Ward, K., & Bales, R. C. (2026). Forest thinning and wildfire do not increase surface-water diversions in California. _Nature Communications_ (article in press). [https://doi.org/10.1038/s41467-026-80391-1](https://doi.org/10.1038/s41467-026-80391-1)

del Campo, A. D., Otsuki, K., Serengil, Y., Blanco, J. A., Yousefpour, R., & Wei, X. (2022). A global synthesis on the effects of thinning on hydrological processes: Implications for forest management. _Forest Ecology and Management_, 519, 120324. [https://doi.org/10.1016/j.foreco.2022.120324](https://doi.org/10.1016/j.foreco.2022.120324)

Stednick, J. D. (1996). Monitoring the effects of timber harvest on annual water yield. _Journal of Hydrology_, 176, 79–95. [https://doi.org/10.1016/0022-1694(95)02780-7](https://doi.org/10.1016/0022-1694%2895%2902780-7)

_The figures are original. The Python scripts that produce them are available on GitHub: [Figure 1](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-22-diversion-drought-response.py) and [Figure 2](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-22-diversion-streamflow-ratio.py)._
