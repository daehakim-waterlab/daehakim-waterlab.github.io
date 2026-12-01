---
layout: post
title: "Two record-hot years, and the rivers dropped"
date: 2026-12-02 05:20:00 +0900
description: "A global analysis finds that streamflow and lake storage fell together in 2023-2024 by more than in any two years since 1991. Most of the missing river flow was in South America, where El Niño and a very warm Atlantic acted at the same time."
tags: streamflow surface-water global-hydrology el-nino drought climate-change
categories: paper-highlights
related_posts: false
---

The years 2023 and 2024 were the two warmest in the instrumental record. A warmer atmosphere holds about 7% more water vapor per degree, and the textbook expectation is a faster water cycle: more evaporation, more rain. So what happened to the water we can actually use, the water in rivers, lakes and reservoirs?

Yongqiang Zhang, Xian Wang and 22 co-authors from 11 countries answer this in a new paper (Zhang et al., 2026). Both streamflow and surface water storage fell, abruptly and at the same time, by more than in any two-year period since 1991. The story of why is less simple than "warming dried the rivers," and that is what makes the paper worth reading closely.

## 1. How do you measure the world's rivers?

Nobody gauges all of the world's rivers, and many gauge records are short, late or not shared. The authors combined three kinds of information:

- **Streamflow** observations from 150 major basins, used to train five machine learning models. The inputs to these models include simulations from several global water models. The result is a monthly streamflow estimate for the whole land surface except Greenland and Antarctica.
- **Lake and reservoir storage** for more than 1.2 million water bodies, from satellites. The paper counts _active_ storage, the part that rises and falls.
- **Water balance data** (precipitation, evapotranspiration and total land water storage, including GRACE satellite gravity data) to work out what caused the changes.

Everything is compared with the 1991–2020 average. So the global streamflow here is observation-based, but it is not simply observed: where gauges are missing, it is a trained estimate.

## 2. What happened

In the authors' reading, the record since 1991 has three phases. Until 2006, river flow and storage swung widely with El Niño and La Niña. From 2007 to 2022, wet and dry anomalies were smaller and mostly canceled out. Then came the drop of 2023–2024:

- **Global streamflow** was 2,040 ± 410 km³ per year below average, or **5.7%**. By my conversion that is a missing flow of about 65,000 m³ every second, all year, for two years.
- **Lake and reservoir storage** was 640 ± 150 km³ below average, or **9.5%** of active storage.

No other pair of years since 1991 falls as low, and extending the record back to 1981 with global hydrological models gives the same answer. In 2025, the third-hottest year on record, streamflow returned close to its long-term mean. Storage was slower: in the paper's Figure 1 it is still below average in 2025.

## 3. One continent, mostly

The global number hides a very uneven map (Figure 1). **South America** lost 17.8% of its streamflow and 16.5% of its surface water storage, and the Amazon had its lowest flow in four decades. North America lost flow and storage too. Europe and Australia gained streamflow while their lakes and reservoirs fell. Africa's storage rose, although with a wide uncertainty range.

![Two panels of dots with error bars by region: anomalies in streamflow and storage, and each region's share of the gross global change](/assets/img/blog/2026-12-02-surface-water-regions.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** Changes in streamflow and in lake and reservoir storage in 2023–2024 relative to 1991–2020. (a) Percentage change within each region. (b) Each region's share of the gross global change, that is, of all gains and losses added up without their signs. Bars show the reported uncertainty. Figure by Daeha Kim, drawn from the values in Fig. 2 of Zhang et al. (2026)._

The headline number, "South America accounted for 70.4% of the global streamflow decline," needs a small note. It is a share of the **gross** change, with gains and losses added as absolute values. If you add the regional shares with their signs, gains and losses outside South America almost cancel (the sum is about −1). In net terms, nearly the whole global drop came from one continent, which the authors also point out when they call the rest of the world's total "negligible."

For storage, the center of the loss was elsewhere: **North America**, with 45% of the gross change, because that is where the large lakes are.

## 4. Why: rain, evaporation or storage?

Streamflow is what remains of precipitation after evapotranspiration and changes in storage. Using this balance, the authors split the cause of the streamflow change into three parts (Figure 2). Globally, less precipitation explains 48%, evapotranspiration 31%, and changes in land water storage (such as soil water, groundwater and snow) 21%.

![Stacked bars of the share of streamflow change attributed to precipitation, evapotranspiration and storage for the globe and six regions](/assets/img/blog/2026-12-02-surface-water-drivers.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** Share of the 2023–2024 streamflow change attributed to each term of the water balance. Only central values are shown; the reported uncertainties are ±1 to ±2 percentage points for the globe and up to ±17 for the continents. The South American values add up to 99, presumably because of rounding. Figure by Daeha Kim, drawn from the values in the text and Fig. 3 of Zhang et al. (2026)._

In South America it was almost all about missing rain (82%); evapotranspiration contributed only 2%. In North America rain led as well, with a larger part for storage. Africa is the opposite: evapotranspiration and storage dominate, and precipitation accounts for only about 10%. The authors describe a contrast between a supply-driven Western Hemisphere and a demand- and storage-driven Eastern Hemisphere. It is a broad pattern with exceptions: in Europe, precipitation also leads, with 77%.

## 5. More rain in the world, less on land

Where did the rain go? On average across three precipitation datasets, the world as a whole received **more** precipitation in 2023–2024 (+5,558 km³ per year), but the surplus fell on the oceans (+6,918) while land received less (−1,359). In Central America, rain shifted from land to the nearby sea. South America was different: the adjacent oceans gained far less than the land lost, so moisture was carried out of the region altogether.

The uncertainties matter here. The land deficit is −1,359 ± 1,976 and the global surplus is +5,558 ± 5,682, so both ranges include zero, and in the paper's Figure 4 one of the three datasets (ERA5) shows a global decrease. The ocean surplus and the South American deficit are much clearer than the global totals.

## 6. Two oceans at once

El Niño usually brings drought to the Amazon, but there have been strong El Niño events before without such losses. Figure 3 compares 2023–2024 with earlier events. The Pacific was about as warm as usual for a strong El Niño. What was unusual was the **Tropical North Atlantic**, which warmed at the same time as the Pacific instead of some months later, and the air over South America.

![Two panels comparing earlier El Niño events with 2023-2024: temperature anomalies, and anomalies in precipitation, streamflow and storage in South America](/assets/img/blog/2026-12-02-surface-water-elnino.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 3.** 2023–2024 (red) compared with earlier El Niño events (grey, mean ± one standard deviation). (a) Sea surface temperature in the Pacific and the Tropical North Atlantic, and air temperature. (b) Anomalies in South America. Figure by Daeha Kim, drawn from the values in Fig. 5B of Zhang et al. (2026)._

According to the authors, the two warm oceans together strengthened the sinking of air and pushed water vapor out of northern South America. They call El Niño the trigger and the warm Atlantic the amplifier. Three pieces of evidence support this:

- The long drought of 2003–2005 also had both oceans warm, while El Niño events acting alone (1992, 2015) brought shorter, single-year drops.
- When El Niño faded in 2025, streamflow recovered even though the world stayed very hot.
- With global warming, the Atlantic warming that comes along with El Niño has grown significantly, while the strength of El Niño itself shows no significant trend.

The second point is important. It means the 2023–2024 drop was **not** a simple response to global temperature. The third explains how warming still matters: by raising the Atlantic background, it may make the same El Niño more damaging.

## 7. Reading it carefully

A few points I would keep in mind:

- **The event is short.** Two years in a 35-year record is an extreme anomaly, not a trend. Streamflow also fell strongly in the mid-2000s.
- **Some numbers in the paper do not line up.** The text calls the Atlantic anomaly "threefold" stronger than in earlier events, but the values printed in Fig. 5B are 0.88 and 0.07°C, a much larger ratio. The caption of Fig. 3 describes the pie charts as the percentage of _river basins_ dominated by each driver, while the text uses the same numbers as shares of the _streamflow deficit_. The main conclusions do not depend on these, but I would check before quoting them.
- **Circulation evidence is diagnostic.** The two-ocean mechanism rests on correlations, comparison of events and circulation anomalies. The main text reports no climate model experiments that remove the Atlantic warming. I read the main article, not the supplementary materials.

## 8. A few thoughts

What stays with me is the place where this happened. We tend to worry about water in dry regions, but the largest loss came from the continent with the largest river on Earth. Ecosystems and societies in humid regions are built on reliable water, and so are their dams, ferries and cities. And while much of the continent was in drought, southern Brazil had exceptional floods in 2024. A continental average can hide both.

The paper also shows how much hydrology gains from looking at flow and storage together. In Europe and Australia, rivers had more water while lakes and reservoirs had less. And as Figure 1 of the paper suggests for 2025, flow can return within a year while storage takes longer. In an [earlier post on water bankruptcy]({% post_url 2026-11-22-water-bankruptcy %}), the question was whether a system can refill after it is drawn down. And as the [post on impact-based drought monitoring]({% post_url 2026-11-21-impact-based-drought-monitoring %}) discussed, a deficit on a map is only the beginning of what drought does.

Finally, the paper does not report results for Korea. It mentions a slight streamflow recovery in East Asia, but a regional average says little about a single country's reservoirs.

**Questions to think about**

1. Streamflow recovered in 2025 although the year was very hot. What does this tell you about the role of global temperature, and what does it not rule out?
2. South America's share of the decline is 70% of the gross change but almost all of the net change. When would you use each number?
3. How would you test whether the warm Atlantic really amplified the drought, rather than just occurring at the same time?

---

**한 줄 요약 (Korean summary).** Zhang 등(2026)은 150개 주요 유역의 유량 관측과 기계학습, 120만 개 이상 수체의 위성 자료를 결합해, 관측 사상 가장 더웠던 2023–2024년에 전 세계 하천 유량(−5.7%)과 호수·저수지의 활용 가능 저수량(−9.5%)이 1991년 이후 가장 크게 동시에 줄었음을 보였다. 유량 감소는 대부분 남미(−17.8%)에서 일어났고, 전 지구 강수는 평균적으로 늘었지만 늘어난 비는 주로 바다에 내려 육지의 강수는 오히려 줄어든 것으로 추정되었다(다만 자료 간 불확실성이 크다). 저자들은 과거의 강한 엘니뇨와 비슷한 세기의 엘니뇨에 이례적으로 따뜻한 열대 북대서양이 동시에 겹치면서 남미에서 수증기가 빠져나가 가뭄이 증폭되었다고 설명하며, 여전히 더웠던 2025년에 엘니뇨가 약해지자 유량이 회복된 점은 기온 상승만으로는 이 감소를 설명할 수 없음을 보여준다. 이 결과는 물이 풍부하다고 여겨 온 습윤 지역도 급격한 물 손실에 취약하며, 온난화로 대서양이 더 따뜻해지면 같은 세기의 엘니뇨라도 피해가 더 커질 수 있음을 시사한다.

---

**Reference**

Zhang, Y., Wang, X., Xia, J., Li, C., Li, X., Xu, Z., Tian, J., Zhao, G., Xie, Y., Zhang, X., Ma, N., Wei, H., Huang, Q., Wang, L., Chaffe, P. L. B., Destouni, G., Chiew, F. H. S., Murray, A. M., Yuan, X., Sutanudjaja, E. H., McPhee, J., Mishra, S., Sivapalan, M., & Blöschl, G. (2026). Abrupt surface water decline during 2023–2024 record warming. _Science_, 394, 1027–1032. [https://doi.org/10.1126/science.aei2575](https://doi.org/10.1126/science.aei2575)

_The figures are original. The Python scripts that produce them are available on GitHub: [Figure 1](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-02-surface-water-regions.py), [Figure 2](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-02-surface-water-drivers.py) and [Figure 3](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-02-surface-water-elnino.py)._
