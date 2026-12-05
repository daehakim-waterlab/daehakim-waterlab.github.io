---
layout: post
title: "Dry to wet in ten days: rapid soil moisture swings and the cost to plant growth"
date: 2026-12-05 23:30:00 +0900
description: "Yang and Zhao (2026) find that abrupt swings between drought and wet soil conditions are becoming more frequent, especially in monsoon regions, and cost global ecosystems about 240 teragrams of carbon uptake a year, with a compound penalty beyond the separate effects of drought and wetness."
tags: soil-moisture drought floods compound-events ecosystem-productivity monsoon
categories: paper-highlights
related_posts: false
---

We usually study droughts and floods as separate hazards, each with its own indices, models and agencies. But in many places they increasingly arrive back to back. In 2024–2025, Southern California went from a multi-year wet spell to extreme dryness, and the grass that had grown in the wet years became fuel for some of the region's most destructive wildfires. Climate scientists call such sudden reversals "hydroclimate whiplash", and a recent review found that they have become 31–66% more frequent in most regions since the mid-twentieth century (Swain et al., 2025).

A new paper in _Nature Climate Change_ by Yuheng Yang and Ruiying Zhao of the National University of Singapore asks what these swings do to ecosystems (Yang & Zhao, 2026). Rather than rainfall, they track the water that plants actually use: soil moisture in the top metre of soil. Their answer is that rapid swings are becoming more common and more abrupt, that they cost global ecosystems a measurable amount of carbon uptake every year, and that the sequence itself does damage beyond the sum of its parts.

## 1. What counts as a rapid swing?

The authors define two kinds of events (Figure 1):

- a **drought-to-pluvial abrupt transition**, where soil moisture stays below its 20th percentile for at least 20 days, then rises above its 80th percentile within 20 days and stays there for at least 5 days;
- a **pluvial-to-drought abrupt transition**, the same sequence in reverse.

The wet stage must also be backed by real rainfall, so that small fluctuations in dry regions are not counted. Two other choices matter. First, the percentiles are computed for each day of the year from a rolling 30-year window, so each event is measured against the climate of its own time. A swing in 2090 is "rapid" relative to the 2060–2090 climate, not to that of the 1960s. Second, the **intensity** of a swing is the change in percentile divided by the number of days it took.

![Two panels of synthetic soil moisture percentile series illustrating a drought-to-pluvial and a pluvial-to-drought abrupt transition, with drought, swing and pluvial stages shaded and the 20th and 80th percentile thresholds marked](/assets/img/blog/2026-12-05-swing-definition.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 1.** How a rapid soil moisture swing is defined, shown with synthetic data, not data from the paper. (a) A drought-to-pluvial transition. (b) A pluvial-to-drought transition. Figure by Daeha Kim, based on the definitions in Yang and Zhao (2026)._

To detect these events from 1950 to 2100, the authors used daily soil moisture from ERA5, three GLDAS land surface models and three global hydrological models (CWatM, PCR-GLOBWB 2 and WEP), the latter driven by five climate models for the future. They checked the products against 184 in situ stations of the International Soil Moisture Network and against satellite soil moisture from SMOS.

## 2. Where they happen, and how they are changing

From 1950 to 2021, the swings were most frequent near the equator. Northern India stood out for drought-to-pluvial transitions, along with the eastern Gulf of California, the Horn of Africa and the northwestern Amazon. Indonesia and the Amazon were the main hotspots for pluvial-to-drought transitions. On global average, the swing stage took 9.4 ± 0.5 days for drought-to-pluvial events and 11.5 ± 0.5 days for the reverse, at intensities of 16.7 ± 2.3% and 11.9 ± 1.7% per day.

All three properties are trending in the same direction: more frequent, faster and more intense. By 2070–2099, drought-to-pluvial transitions are projected to be 1.3 ± 0.3 times as frequent as in 1950–1979 under the low-emission scenario SSP1-2.6, and 1.5 ± 0.5 times under the high-emission SSP5-8.5. The corresponding values for pluvial-to-drought transitions are 1.2 ± 0.2 and 1.3 ± 0.4 (Figure 2a). The largest increases are projected for the tropics.

The area affected is growing too. In 1950–1979, the two kinds of swings affected about 9.8 and 5.5 million km², together about 11% of the land surface outside Antarctica. Under SSP5-8.5, these areas are projected to grow to 1.6 and 1.4 times their baselines, with North and East Asia emerging as new hotspots alongside the Amazon. Forests and croplands account for much of the expansion: about 1.6 million km² of additional forest and 0.8 million km² of additional cropland would be exposed to drought-to-pluvial swings.

## 3. The cost to ecosystem productivity

To estimate the effect on plants, the authors used gross primary productivity (GPP), the carbon taken up by photosynthesis, from the FLUXCOM-X product, which upscales eddy-covariance measurements to the globe. For each affected grid cell, they built a counterfactual from a weighted combination of similar cells that did not experience a swing, a "synthetic control" method borrowed from economics. The difference between the observed and counterfactual GPP is the loss attributed to the swing.

Over 2001–2021, the losses averaged **171 ± 56 TgC per year** for drought-to-pluvial events and **69 ± 34 TgC per year** for pluvial-to-drought events, about 240 TgC per year in total (Figure 2b). Forests accounted for about half of the losses, and croplands came second, with large losses in eastern China, India and Mexico.

Two findings stand out to me:

- **The swing itself hurts.** During drought-to-pluvial events, daily GPP anomalies were −0.16 gC m⁻² per day in the drought stage, −0.20 in the swing stage and −0.15 in the wet stage. The transition is at least as damaging as the extremes on either side, so studying the drought and the flood separately misses part of the loss.
- **The sequence adds a penalty.** The authors estimated the effect of each stage separately and compared their sum with the effect of the whole sequence. The sequence was worse by 21 ± 9 TgC per year for drought-to-pluvial events and 14 ± 5 TgC per year for the reverse. This compound effect is about 15% of the total loss. A plausible explanation is that ecosystems hit by drought have no time to recover before they are waterlogged, or that plants that grew rapidly in the wet stage are suddenly short of water.

![Two panels: projected multiples of the 1950-1979 baseline in the frequency and affected area of rapid swings by 2070-2099, and annual gross primary productivity losses from the two kinds of swings over 2001-2021, with the compound part highlighted](/assets/img/blog/2026-12-05-swing-numbers.png){: style="width: 100%; height: auto;" data-zoomable="" }

_**Figure 2.** (a) Projected frequency and affected area of rapid swings in 2070–2099, as multiples of the 1950–1979 baseline; error bars show ±1 standard deviation across source groups. (b) Annual GPP losses attributed to rapid swings over 2001–2021, with the compound part hatched. Figure by Daeha Kim, drawn from values reported by Yang and Zhao (2026)._

For scale, the authors compare their estimate with the effect of ENSO: global GPP anomalies of about −1.08 PgC per year during El Niño and +1.63 PgC per year during La Niña (Zhang et al., 2019). The swing-induced loss is about a quarter of the El Niño anomaly, and comparable to estimates for flash droughts. That is not small for a phenomenon that, until recently, was not counted at all. As I wrote in [the previous post]({% post_url 2026-12-05-record-el-nino-2027 %}), a record El Niño is under way, so the two signals will overlap in the coming months.

## 4. The monsoon connection

The global hotspots of swings coincide with the monsoon regions. Within monsoon domains, drought-to-pluvial transitions were 9.8 ± 0.5 times as likely during the monsoon season as during the rest of the year, and pluvial-to-drought transitions 7.8 ± 0.7 times. East Asia had the strongest seasonal concentration of drought-to-pluvial events.

The timing is tight. Drought-to-pluvial transitions peak about two days after the start of an active monsoon phase, when intense rain arrives. Pluvial-to-drought transitions follow monsoon breaks and retreats within one or two days, as soils dry after the rain stops. Strong monsoon years raised the probability of both kinds of swing, and over 1950–2021, trends toward an earlier monsoon onset were matched by earlier drought-to-pluvial swings.

The drivers also differ by direction. Drought-to-pluvial swings are mainly driven by rainfall surpluses. Pluvial-to-drought swings are dominated by high atmospheric demand for water, alone or together with a lack of rain, much like flash droughts. Human water use matters as well: irrigation and groundwater pumping appear to amplify swings in the heavily managed croplands of South and East Asia.

## 5. A few thoughts

**A useful definition.** Defining swings with soil moisture rather than rainfall has a clear advantage: it measures what plants experience. A heavy rain on dry soil that soaks in and disappears within days is not a swing; one that fills the soil profile is. The authors show, for example, that a snowfall can look like a sudden wet spell in precipitation indices, while soil moisture correctly stays dry until the snow melts. The rolling baseline is also a deliberate choice. It separates changes in volatility from a simple drift toward wetter or drier conditions. With a fixed 1950–1979 baseline, the late-century frequencies were even higher.

**Relevance for Korea.** East Asia's monsoon rainy season, the _jangma_, often follows a dry spring, and the paper projects that East Asia will become a hotspot of expanding swings. For our water management, this suggests that drought response and flood preparation should not be planned as separate seasons. Reservoirs drawn down for drought relief may need to switch to flood control within days. It also connects to the argument for [impact-based drought monitoring]({% post_url 2026-11-21-impact-based-drought-monitoring %}): an index that declares a drought over as soon as it rains will miss the extra damage from the transition itself.

**Cautions.**

- The soil moisture products disagree on absolute magnitudes, most of all in dry regions with few observations, such as central Australia, the Sahara and Central Asia. The reanalyses matched the in situ stations better than the hydrological models, but the future projections come only from the hydrological models.
- The standard deviations are large: for example, 1.5 ± 0.5 times for the high-emission frequency projection, based on only three hydrological models.
- The GPP data come from FLUXCOM-X, a machine-learning upscaling that is itself driven partly by meteorological inputs. The authors' comparison with eddy-covariance sites is reassuring, but the global loss is still a model-based estimate.
- The 2001–2021 analysis does not include longer-term adjustments by vegetation, such as acclimation or shifts in species composition.
- The top metre of soil is a practical global choice, not the true root zone, although a sensitivity test with rooting depths gave similar patterns.

**Questions to think about**

1. In your region, do drought and flood management plans assume that the two never happen within the same month? What would change if they did?
2. The compound effect is about 15% of the total loss. What field measurements would be needed to confirm a compound penalty at a single site?
3. Should drought indices include a "recovery" stage, so that a drought is not declared over until ecosystems and water supplies have actually recovered?

---

**한 줄 요약 (Korean summary).** Yang과 Zhao(2026)는 재분석 자료와 전 지구 수문 모형의 일 단위 상부 1 m 토양수분을 이용해, 토양이 가뭄 상태(20번째 백분위 미만)에서 20일 이내에 습윤 상태(80번째 백분위 초과)로, 또는 그 반대로 급변하는 사건을 1950–2100년에 걸쳐 분석했다. 이러한 급변은 적도와 몬순 지역에서 가장 잦고, 점점 더 잦고 빠르고 강해지고 있으며, 고배출 시나리오에서는 2070–2099년까지 가뭄→습윤 전환이 1.5배, 습윤→가뭄 전환이 1.3배로 늘어나고 동아시아도 새로운 핫스폿이 될 것으로 전망되었다. 합성 대조군 방법으로 추정한 결과, 2001–2021년 급변으로 인한 전 지구 총일차생산량 손실은 연평균 약 240 TgC로 산림과 농경지에서 가장 컸고, 가뭄과 습윤 단계를 따로 더한 것보다 연속 사건의 피해가 약 15% 더 커서 순서 자체가 추가 피해를 낳는 것으로 나타났다. 장마 직전 봄 가뭄이 잦은 우리나라에서도 가뭄 대응과 홍수 대비를 별개의 계절로 계획하기보다 짧은 기간 안의 급전환을 함께 고려해야 한다는 점을 시사하지만, 토양수분 자료 간 차이가 크고 총일차생산량도 모형 기반 추정치라는 한계가 있다.

---

**References**

Swain, D. L., Prein, A. F., Abatzoglou, J. T., Albano, C. M., Brunner, M. I., Diffenbaugh, N. S., et al. (2025). Hydroclimate volatility on a warming Earth. _Nature Reviews Earth & Environment_, 6, 35–50. [https://doi.org/10.1038/s43017-024-00624-z](https://doi.org/10.1038/s43017-024-00624-z)

Yang, Y., & Zhao, R. (2026). Rapid soil moisture swings emerge as a constraint on terrestrial ecosystem productivity. _Nature Climate Change_. [https://doi.org/10.1038/s41558-026-02819-2](https://doi.org/10.1038/s41558-026-02819-2)

Zhang, Y., Dannenberg, M. P., Hwang, T., & Song, C. (2019). El Niño–Southern Oscillation-induced variability of terrestrial gross primary production during the satellite era. _Journal of Geophysical Research: Biogeosciences_, 124, 2419–2431. [https://doi.org/10.1029/2019JG005117](https://doi.org/10.1029/2019JG005117)

_The figures are original. The Python scripts that produce them are available on GitHub: [Figure 1](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-05-swing-definition.py) and [Figure 2](https://github.com/daehakim-waterlab/daehakim-waterlab.github.io/blob/main/scripts/blog/2026-12-05-swing-numbers.py)._
