---
layout: post
title: "Grow, then dry: how wet-to-dry transitions mark the world's wildfire hotspots"
date: 2026-12-14 03:00:00 +0900
description: "He et al. (2026) link two decades of satellite-detected burned area to sub-seasonal transitions from unusually wet to dry conditions, find that these transitions have intensified, and map where people living at the edge of wildlands are most exposed."
tags: wildfire hydroclimatic-whiplash drought compound-events spei wildland-urban-interface
categories: paper-highlights
related_posts: false
---

In early 2025, wildfires in Los Angeles killed more than 30 people and displaced about 200,000. They broke out during a record-dry period that followed a wet one: vegetation that grew in the wet years became fuel when the rain stopped. Fire scientists have long known that a wet season can set up a bad fire season. A new paper in _Nature Communications_ by Kunlong He of Sun Yat-sen University and an international team, including John Abatzoglou, Amir AghaKouchak and Vijay Singh, tests this idea globally (He et al., 2026).

The question is simple: across the world, are fires more likely, or larger, when a wet spell is followed within weeks by a dry one? The authors call these sub-seasonal **wet–dry transitions** (WDTs), one direction of what is often called hydroclimatic whiplash.

## 1. How a wet–dry transition is defined

The authors used daily burned area from the MODIS satellites for 2001–2021, excluding agricultural burning, and a daily 90-day Standardized Precipitation Evapotranspiration Index (SPEI), which measures how wet or dry the recent climatic water balance (precipitation minus potential evapotranspiration) is relative to normal.

For each burned grid cell, they looked back over a window of 60–90 days before the fire and split it in half (Figure 1):

- in the earlier **wet window**, at least 60% of days had to be above a wet threshold (the 70th to 95th percentile of SPEI, depending on the test);
- in the later **dry window**, just before the fire, a continuous dry spell below a dry threshold (the 30th to 5th percentile) had to cover at least 60% of the window.

They also measured the **intensity** of each transition and the **transition time**, the gap between the end of the wet phase and the start of the dry phase.

![Synthetic 90-day SPEI series over the 90 days before a wildfire, with a wet window above the wet threshold followed by a dry window below the dry threshold, the transition time marked between them, and the fire at day zero](/assets/img/blog/2026-12-14-wdt-window.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** How a wet–dry transition before a fire is identified, shown with synthetic data, not data from the paper. The thresholds and window lengths were varied in sensitivity tests. Figure by Daeha Kim, based on the definitions in He et al. (2026)._

## 2. Are transitions linked to fire?

The main association test uses **convergent cross mapping**, a method from nonlinear dynamics that asks whether the history of one variable carries information about another in a way consistent with a causal influence. Across regions, the median strength of the link between transition intensity and burned area was 0.86 on a scale up to 1, and strong links were found on every inhabited continent.

A more familiar statistic gives a more modest picture (Figure 2a). Pooling all locations and seasons, the probability of fire was not higher under WDT conditions (relative risk 0.91, 95% CI 0.80–1.02). Comparing like with like, within the same location and season, fire was 12% more likely after a wet–dry transition (relative risk 1.12, 95% CI 1.05–1.20). The difference between the two numbers is a reminder that wet–dry transitions are more common in places and seasons that do not burn much anyway, so the effect only appears once those differences are controlled.

The link also depends on the time scale. Shorter transitions were linked to fire mainly in Africa and South America, while longer and more intense transitions extended the link to North America, Asia and Oceania.

## 3. Intensifying transitions, and where they burn

Over 2001–2021, the burned area associated with wet–dry transitions grew only slightly, by 2.5% of its period mean according to the linear trend. The transitions themselves changed much more: their intensity grew by 35.2% and their transition time by 34.3% (Figure 2b). These trends were significant for the field as a whole, although the authors note honestly that no single grid cell remained significant after correcting for multiple tests.

The largest increases in WDT-associated burned area were in southeastern South America, eastern southern Africa, Central Africa, Southeast Asia and northern Australia. Shrublands, savannas and grasslands burned more after transitions than forests and croplands. Africa had both the largest WDT-associated burned area and the fastest growth.

Which landscapes respond? A machine-learning model (XGBoost, interpreted with SHAP values) showed that the transition's intensity mattered most in **moderately productive, fuel-limited** landscapes. There, a wet spell can grow the fuel that is normally missing, and a dry spell then dries it out. Satellite data support this: in most hotspot regions, dry-matter productivity rose during the wet phase and the moisture content of live fuel dropped during the dry phase. Wet tropical forests, where fuel is plentiful but rarely dry, and deserts, where fuel is too scarce, showed little sensitivity.

![Three panels: relative risk of fire under wet-dry transition conditions pooled globally and within location and season; trend-derived changes in burned area, transition intensity and transition time over 2001-2021; and continental shares of people exposed in interface and intermix wildland-urban interface areas](/assets/img/blog/2026-12-14-wdt-numbers.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** (a) Relative risk of fire under wet–dry transition conditions. (b) Changes over 2001–2021 derived from linear trends, as percentages of the period means. (c) Shares of the people exposed to WDT-associated fires in two kinds of wildland–urban interface, by continent. Figure by Daeha Kim, drawn from values reported by He et al. (2026)._

## 4. Who is exposed

The authors overlaid WDT-associated burned area on a global map of the **wildland–urban interface** (WUI), where homes meet or mix with wildland vegetation. "Intermix" areas have homes scattered within vegetation; "interface" areas have homes next to large wildland patches. On a multi-year average, about 70,000 people in intermix areas and 29,000 in interface areas were exposed, and these numbers rose by roughly 6,000 and 3,000 people per year over the study period. Africa accounted for most of the exposed population, 90% in intermix and 67% in interface areas (Figure 2c). At the country level, the largest exposure estimates were in Cambodia, the Republic of the Congo, Uganda, Angola, Brazil, India and China.

The authors are careful to call this an exposure screening, not a risk assessment. Their index does not include vulnerability, building materials, firefighting capacity or evacuation, and the WUI definitions, based on US thresholds, may not fit dispersed rural settlements in Africa or South Asia.

## 5. A few thoughts

**Two views of the same whiplash.** Recently I wrote about [rapid soil moisture swings and their cost to plant growth]({% post_url 2026-12-05-rapid-soil-moisture-swings %}). That study measured transitions in soil moisture and looked at photosynthesis; this one uses a climatic index (SPEI) and looks at fire. Together they describe one mechanism from two sides: a wet phase grows biomass, and an abrupt dry phase both stresses the plants and turns their growth into fuel. It would be interesting to repeat this analysis with soil moisture, which reflects what vegetation actually experiences, rather than SPEI.

**What this means for fire forecasting.** Fire danger systems mostly track current dryness, wind and temperature. This paper suggests that the antecedent wet season should also count, especially in grasslands and savannas. That is a forecasting opportunity: a wet season is observed weeks or months before the fire season, and the authors note that teleconnections such as ENSO can drive these transitions. With a [record El Niño]({% post_url 2026-12-05-record-el-nino-2027 %}) now under way, several of the regions highlighted here, including southeastern South America, Southeast Asia and Australia, will see unusual rainfall patterns in the coming months.

**Relevance for Korea.** Korea's large fires occur mostly in dry, windy springs, in forests with scattered villages, the kind of setting the paper calls intermix. Whether wet–dry transitions play a role here is not answered by this global study, but it would be worth testing whether wetter-than-normal summers and autumns, followed by dry winters and springs, are followed by larger spring fires.

**Cautions.**

- The study shows associations, not proven causes. Convergent cross mapping is suggestive, but the simpler pooled relative risk was not significant.
- The XGBoost models explain burned area well within the sample (mean R² of 0.87), but that is not the same as predicting new fire seasons.
- MODIS misses small and short-lived fires, and separating wildfires from managed burning is difficult in some regions.
- The 2001–2021 record is short for trends, and no individual grid cell trend survived correction for multiple testing.
- Large-scale climate modes, such as ENSO, were not included in the analysis.

**Questions to think about**

1. If a wet season increases fire risk in fuel-limited landscapes, should fire danger ratings include an index of antecedent wetness?
2. Would the results change if soil moisture or vegetation data, rather than SPEI, were used to define wet and dry phases?
3. How would you design a local study to test whether wet–dry transitions precede large spring fires in Korea?

---

**한 줄 요약 (Korean summary).** He 등(2026)은 2001–2021년 MODIS 위성 산불 피해 면적과 일 단위 90일 표준강수증발산지수(SPEI)를 결합해, 산불 직전 60–90일 동안 습윤한 시기가 이어진 뒤 짧은 기간 안에 건조한 시기로 바뀌는 "습윤-건조 전환"이 전 지구 산불과 어떻게 연결되는지 분석했다. 비선형 수렴 교차 사상 분석에서 전환 강도와 산불 면적의 연관성은 중앙값 0.86으로 강했고, 같은 지역과 계절끼리 비교하면 전환 조건에서 산불 발생 확률이 12% 높았으며(전체를 단순 합치면 유의하지 않음), 전환의 강도와 전환 시간은 2001–2021년 동안 각각 35.2%와 34.3% 증가했다. 영향은 습윤기에 연료가 자라고 건조기에 마르는 중간 정도 생산성의 연료 제한 경관, 즉 관목지와 사바나, 초지에서 가장 컸고, 남미 남동부, 아프리카 중부와 남동부, 동남아시아, 호주 북부에서 크게 늘었으며, 산림과 주거지가 섞인 지역의 노출 인구는 아프리카에 집중되었다. 상관 기반의 단기 분석이라는 한계는 있지만, 산불 위험 평가가 현재의 건조도뿐 아니라 그 이전의 습윤기까지 함께 고려해야 하며, 우리나라 봄철 산불에서도 앞선 계절의 습윤-건조 전환이 영향을 주는지 검토해 볼 만하다는 점을 시사한다.

---

**Reference**

He, K., Zhao, D., Chen, X., Abatzoglou, J., Dong, C., AghaKouchak, A., Xu, C.-Y., Liang, Q., Chen, H., Tan, X., Brocca, L., Xia, J., Yin, C., Singh, V. P., & MacDonald, G. (2026). Sub-seasonal wet-dry transitions mark global wildfire hotspots. _Nature Communications_. [https://doi.org/10.1038/s41467-026-80375-1](https://doi.org/10.1038/s41467-026-80375-1)

_The figures are original. The Python scripts that produce them are available on GitHub: [Figure 1](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-14-wdt-window.py) and [Figure 2](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-14-wdt-numbers.py)._
