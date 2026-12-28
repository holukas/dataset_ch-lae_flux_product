# Known Issues

This page lists the open points that affect users of FP2026.1 and of the [current processing](Current_Processing.md), which is
not released. A section that concerns only the LI-7500 years says so. The limitations of a
single meteorological variable are on the page of that variable under
[Meteorological data](Meteo_Data.md). The release details are under
[Dataset versions](Dataset_Versions.md). The
[Issues](https://github.com/holukas/dataset_ch-lae_flux_product/issues) of the repository track the
planned work.

## No measured `H` from 10 January to 20 March 2019

There is no measured sensible heat flux from 10 January 2019 15:15 to 20 March 2019 18:45
(`TIMESTAMP_MIDDLE`). The gap is 3320 half-hours. The gas fluxes `FC`, `NEE` and `LE` have the
same gap. The gap-filled series `H_L3.1_L3.3_CUT_NONE_QCF_gfXG` fills the period with values from
the model only. `FLAG_H_L3.1_L3.3_CUT_NONE_QCF_gfXG_ISFILLED` marks these values.

The gap has two causes:

- In setup period `2019_2` (10 to 17 January 2019), both LI-7200 units were defective. This period
  has no Level-1 run, so its sonic data were not processed.
- In `2019_3` (17 January to 20 March 2019), the open-path LI-7500 replaced the LI-7200. Its run is
  processed with the other `IRGA75` fluxes, but neither release uses it. For this period, the
  merged record of the current processing uses the gap-filled LI-7200 data.

The same sonic operated during the full period, so `H` could be computed for both setup periods.
This point is under review. [Level-4.1](L4.1.md) lists the other long gaps.

## `H` in 2024 is lower than in the other years

| Annual mean `H` (W m^-2^) | 2024 | Other full years, 2016 to 2025 |
|---|---|---|
| Level-1, before quality control | 25.8 | 33.9 to 51.8 |
| Gap-filled | 25.1 | 32.4 to 45.4 |

: Annual mean sensible heat flux of 2024 against the other full years. {#tbl-h-2024}

The Level-1 `H` of 2024 is about one third lower than in the other years. The cause is the
weather. In 2024, incoming shortwave radiation was 12 % below the other years. The rain sum was the
highest of the period (1151 mm), and `VPD` was the lowest. No instrument fault was found, so the
low `H` of 2024 is not an artefact.

## MDS in spring 2016

The measurements of the start-up period (1 March to 25 May 2016) were removed, so the gap includes
the leaf-out. MDS fills this gap from records far away in time. It gives a much larger uptake than
XGBoost:

| April-May 2016 `NEE` (`CUT_50`, gC m^-2^) | MDS | XGBoost |
|---|---|---|
| Current processing | -274 | -82 |
| FP2026.1 | -235 | -113 |

: Sum of `NEE` over April and May 2016 by gap-filling method. {#tbl-mds-2016}

In the other years, the April-May sums of both methods are between -16 and -188 gC m^-2^. XGBoost
is the gap-filling method of this dataset. MDS is included only for comparison. Use the XGBoost
series (`_gfXG`). See [Level-4.1](L4.1.md).

## The LI-7500 fluxes are not part of FP2026.1

FP2026.1 contains only fluxes of the enclosed-path LI-7200 (`IRGA72`), from 11 January 2016.
The fluxes of the open-path LI-7500 (`IRGA75`) for 2004-2015, with the CO~2~ flux corrected at
[Level-1.1](L1.1.md), are under investigation and not released. In the merged record of the
current processing, `FLAG_FLUX_SOURCE` gives the analyser of each half-hour.
[Current processing](Current_Processing.md#what-it-adds) lists the LI-7500 data that the record
leaves out.

[Problems of the open-path fluxes](L1.1_Open_Path_Issues.md) gives an overview of all known problems of the LI-7500
and their solutions. The sections below give the details.

## The heat flux of the winters 2012 to 2016 is often wrong {#wrong-heat-flux}

This concerns `H` and `NEE` of the LI-7500 from December 2011 to February 2016. In these winters, 12 to 20 % of the
measured `H` values at night are implausible (above 150 or below -150 W m^-2^), against 3 to 6 % in the other winters. The
filters of the chain remove most of them from `H`: 2 to 3 % are left. But the CO~2~ flux of the LI-7500 is calculated with the
measured `H`, so it is wrong in these half-hours too. The cause in the sonic anemometer is not known.

The current processing does not treat this problem. TREE, the correction of [Level 1.1](L1.1.md), removes a part of the error. The recommended correction
repairs it at night and removes the half-hours by day
([Problems of the open-path fluxes](L1.1_Open_Path_Issues.md#wrong-h)).

## The storage term of the LI-7500 drifts

This issue concerned `NEE` and the storage term of 2004-2017 in the first LI-7500 runs of the
current processing. The run of 4 November 2026 and all later runs correct it. The storage term of the
LI-7200 is not affected. The annual sum of a storage term should be about zero:

| Storage term (gC m^-2^ per year) | Annual sums | 2016-2017 overlap |
|---|---|---|
| LI-7500, single-point (`SC_SINGLE_gfRMED_L3.1`), 2004-2017, before the screen | -25 to -196 | -159 |
| LI-7500, with the screen (current processing) | -5 to +39 | +32 (2016), +6 (2017) |
| LI-7200 | -23 to +15 | +0.7 |

: Annual sums of the storage term of the two analysers. {#tbl-storage-drift}

The cause is the CO~2~ concentration of the LI-7500. When the windows are wet or blocked, when the
AGC is above 55, or after rain, the concentration reads 33 to 106 ppm too high. Across its gaps,
the concentration rises by 12.4 ppm (median). The rise falls into the gap, so the storage term does
not count it. But the return after the gap enters the storage term as a negative flux.

This effect explains about 130 of the 160 gC m^-2^ per year of the drift. The concentration error
changes the flux itself by less than 1 %. Thus it does not explain the low fluxes of the LI-7500
in humid conditions that the next sections describe.

The current chain applies a screen to the concentration readings.
[Current processing](Current_Processing.md#applied-since-the-run-of-4-november-2026) lists the conditions of
the screen. [Level 3.1](L3.1.md#drift-of-the-li-7500-storage-term) gives the method, the evidence
and the tests. Compared with the processing without the screen (`CUT_50`), the screen gives:

- a storage term of -5 to +39 gC m^-2^ per year in 2004-2015, with little sensitivity to the
  settings;
- an annual `NEE` higher by about 70 gC m^-2^ per year in 2004-2015 and by 118 in 2016-2017;
- a gap to the LI-7200 in the overlap that is smaller by about 120 of about 400 gC m^-2^ per year.

The remaining storage sums of the LI-7500 are small. Their mean is +13 gC m^-2^ per year in
2004-2015, against -23 to +15 for the LI-7200.

## The LI-7500 misses the wet half-hours

This concerns `NEE` of the LI-7500 in 2004-2015. The correction of [Level-1.1](L1.1.md) works on the
half-hours that the LI-7500 measured. Most of the remaining difference to the LI-7200 is in the
half-hours that the LI-7500 did not measure.

The LI-7500 loses many half-hours in wet weather (rain, fog, dew, water on the windows). In these
conditions, the LI-7200 still measures. Gap-filling learns only from the conditions that the
LI-7500 measured, so it fills these gaps with too much uptake. Open-path analysers are known to
lose data in wet weather. However, no published study was found that quantifies the resulting bias
against a co-located enclosed-path analyser.

In the 2016-2017 overlap, the LI-7500 shows more uptake than the LI-7200: 436 gC m^-2^ more in
2016 and 370 gC m^-2^ more in 2017. About 96 % of this gap is in the half-hours that at least one
analyser gap-filled. Thus the gap is mostly a property of the gap-filling, not of the measured
flux. [Comparisons of the LI-7500 years](IRGA75_Comparisons.md#the-2016-2017-overlap) gives the
full split.

The humid half-hours show where the gap comes from. At a relative humidity of 99.5 % or more, the
LI-7500 measures only 8 to 9 % of the half-hours. The two gap-filling models fill the other
half-hours very differently:

| Filled `NEE` at 99.5 % RH or more (µmol m^-2^ s^-1^) | LI-7500 | LI-7200 |
|---|---|---|
| Before the storage correction | 0.1 to 0.5 | 3.0 to 3.5 |
| With the storage correction (current processing) | 0.95 | 3.33 |

: `NEE` that the gap-filling model of each analyser gives for the humid half-hours that the LI-7500
did not measure, 2016-2017. {#tbl-humid-filled}

The humid half-hours that the LI-7500 does measure read only 0.3 to 1.1 µmol m^-2^ s^-1^ low
(medians, not stable between the two years). Thus the deficit is mostly in the gaps where the
LI-7500 measured nothing, mostly in rain. The model of the LI-7500 never sees a flux during rain,
but the LI-7200 measures it.
[Biases of the LI-7500 NEE against a climate baseline](#biases-of-the-li-7500-nee-against-a-climate-baseline)
describes the effect on the LI-7500 years 2004-2015.

## Nighttime NEE of the LI-7500 is too low on cold and humid nights

This concerns nighttime `NEE` of the LI-7500 in 2004-2015. The measured nighttime `NEE` of the
LI-7500 falls with humidity and cold. In 2016-2017, below 5 °C and at a relative humidity of 99.5 %
or more, its median after all quality tests is +0.9 µmol m^-2^ s^-1^. Under these conditions,
39 % of the values are negative, which would mean uptake in the dark. The LI-7200 stays near
+2 µmol m^-2^ s^-1^ (+1.8 to +2.4) in every humidity class, with 10 to 13 % negative values.

An analysis of November 2026 (scratch analysis; a notebook is to follow) examined the cold nights
(November to March, below 2 °C) of the LI-7500. It compared them with a model of the LI-7200 nights
of 2016-2025 under the same conditions:

- **The bias is in the measured covariance** of vertical wind and CO~2~ density. The density (WPL)
  terms, the storage term, the calibration of the CO~2~ and H~2~O readings, the spectral correction
  and the time lag together account for at most about 0.1 µmol m^-2^ s^-1^.
- **It has three nearly independent parts:** overcast or foggy nights (cloud cover estimated from
  incoming longwave radiation and air temperature), calm air, and a wet window (AGC above 50). Clear
  cold nights are approximately unbiased from 2008. The correction of [Level-1.1](L1.1.md) removes
  most of the calm-air part, because it depends on wind. The overcast and wet-window parts remain.
- **It does not change over time.** Under the same conditions, the bias is the same from 2005/06
  to 2016/17. It appears larger before 2016 for two reasons. The winters were colder. Also, the
  humidity probe was changed in January 2016, so a selection by relative humidity picks different
  nights before and after the change ([RH](Meteo_Data_RH.md#known-limitations)).
- **Its size in the product:** cold-night `NEE` of 2004-2015 is about 1.2 µmol m^-2^ s^-1^ too low.
  This is about 53 gC m^-2^ per year towards uptake. About 90 % of this bias is in gap-filled
  overcast nights. Nights above 2 °C were not analysed.

Fog or rime on the windows explains only the wet-window part. The cause of the overcast and
calm-air parts is not known. A possible cause is heat that enters the optical path and that the
sonic anemometer does not register. This cause cannot be tested without the raw data.

Many of these nights pass the quality tests, and gap-filling learns from them.
[Level-3.2](L3.2.md) removes the clearest cases. It removes four fog episodes in 2004, 2013 and 2014
by hand. With a test, it also removes whole nights with a median that is clearly below zero. Nights
that read too low without a clearly negative median remain. Calm and cold nights also remain too
low after the correction of [Level-1.1](L1.1.md#known-limitations).

In the 2016-2017 overlap, both analysers used the same sonic anemometer. The median difference of
nighttime `NEE` (LI-7500 minus LI-7200, in µmol m^-2^ s^-1^) is:

- at a relative humidity of 99.5 % or more, about -1.1 below 0 °C and -0.4 at 0-5 °C;
- at 97-99.5 %, -0.6 to -0.9 (below 0 °C and at 5-10 °C);
- below 97 % and below 10 °C, +0.2 to +0.9.

The automatic gain control (AGC) value of the LI-7500 does not separate these records. One test
removed every LI-7500 nighttime record below 5 °C at 99.5 % relative humidity or more, whatever its
sign. This removal is not adopted. It removes about 4 % of the nighttime records. But it widens the
gap to the LI-7200 in the overlap by 29 to 127 gC m^-2^ per year. The cause is that the
gap-filling then extrapolates the humid nights even lower.

What this means for the data:

- Measured and gap-filled nighttime `NEE` of the LI-7500 years is likely biased towards uptake on
  cold overcast, foggy and calm nights. The bias is about 53 gC m^-2^ per year in 2004-2015. This
  bias is part of the night deficit under
  [Biases of the LI-7500 NEE against a climate baseline](#biases-of-the-li-7500-nee-against-a-climate-baseline),
  not an addition to it. Most of the bias of the annual sums is in the humid gaps, not in the
  measured nights (see [The LI-7500 misses the wet half-hours](#the-li-7500-misses-the-wet-half-hours)).
- `RECO` from the nighttime partitioning is fitted on these nights and is likely too low in winter.
- Do not compare LI-7500 and LI-7200 nights selected by a relative humidity near saturation. The
  selection differs between the two humidity probes.

This issue is not resolved in the current processing. The tests of December 2026 recommend to remove all half-hours below 5 °C with a
relative humidity of 99 % or more, because the LI-7500 loses the CO~2~ signal there
([Problems of the open-path fluxes](L1.1_Open_Path_Issues.md#cold-saturated-air)). This brings the annual
sums closer to the LI-7200, with MDS and with XGBoost ([Gap-filling](L1.1_Open_Path_Issues.md#gap-filling)). The earlier test above used the
correction TREE and gave the opposite.

## Biases of the LI-7500 NEE against a climate baseline

This concerns `NEE` of the LI-7500 in 2004-2015. The LI-7500 years cannot be checked against a second
analyser. Instead, they are compared with a climate baseline. The baseline is a model of daytime
and nighttime `NEE`, trained on the LI-7200 years 2016-2025 with meteorological drivers only. For
the weather of another year, the model gives the `NEE` that the forest of 2016-2025 would have
exchanged under that weather.

| Period | Night | Day |
|---|---|---|
| LI-7500, 2004-2009 | about -200 to -250 | about +230 (single years +200 to +370 with the storage correction) |
| LI-7500, 2010-2015 | about -200 to -250 | about 0 |
| LI-7500, 2016-2017 overlap | about -200 to -250 | -105 (-34 with the storage correction) |
| LI-7200 years | -40 to +30 | -280 to +150 |

: Difference of the gap-filled `NEE` (`CUT_50`) to the climate baseline, in gC m^-2^ per year,
computed with the correction of [Level 1.1](L1.1.md) at full size in every year, before the daytime
scale of 0.6 before 2008. {#tbl-baseline-bias}

- **Night: about -200 in every LI-7500 period.** This is the deficit of the humid gaps that
  [The LI-7500 misses the wet half-hours](#the-li-7500-misses-the-wet-half-hours) describes.
- **Day: about +230 in 2004-2009.** The uncorrected LI-7500 flux of these years matches the
  baseline. Thus the correction of [Level 1.1](L1.1.md) at full size over-corrects their daytime
  flux. A comparison of the raw data with a reference analyser in October 2005 confirms a smaller
  heating effect: 0.4 to 0.7 of full size
  ([Approaches to the correction](L1.1_Approaches.md#investigations-at-ch-lae)). Thus the chain
  scales the daytime heating part by 0.6 before 2008. This scale lowers the annual `NEE` of
  2004-2007 by 164 to 266 gC m^-2^ per year ([Level 1.1](L1.1.md#known-limitations)). In 2008-2009,
  the daytime part is not scaled, because the raw data and the wind test give about full size there.

In the annual sum, the night deficit and the remaining daytime excess partly offset each other.
Thus the annual sums show no clear step at the change of analyser. The mean is +38 gC m^-2^ per year
in 2004-2015 and -23 in 2016-2025
([overview of the merged NEE record](notebooks/90_OVERVIEW/FLUX_NEE.html)).

The baseline describes the forest of the LI-7200 years. Thus it cannot show whether the forest
itself changed. Against the baseline, a real difference of the forest in 2004-2009 would appear as
a bias of the same kind. Checks of the analyser, the raw data and the calibration found no fault of
the measured flux. [Comparisons of the LI-7500 years](IRGA75_Comparisons.md#what-this-means)
discusses whether the forest changed. It also compares the early years with FLUXNET,
@etzold_carbon_2011 and the biometric estimates.

Tested and not adopted:

- **Scaling the daytime correction of 2004-2007 by 0.2.** It brings those days to the baseline, but
  2008-2009 stay high. The annual sum then jumps from -393 gC m^-2^ in 2007 to +51 in 2008.
- **Filling the humid gaps from a LI-7200 model.** It halves the night deficit and reduces the
  overlap gap to about -100 gC m^-2^ per year. But it adds +85 to +120 by day, and its effect in
  2004-2015 cannot be checked.
- **All corrections together**, with the storage correction, give a record that is homogeneous
  against the baseline. This result is largely by construction. The baseline comes from the LI-7200
  years, and the corrections would also remove a real change of the forest.
- **A variant of the Level-1.1 correction with a nighttime heat term from incoming longwave
  radiation** changes little.

What this means for the data:

- The annual `NEE` of all LI-7500 years has a nighttime bias towards uptake of about
  200 gC m^-2^ per year. The current processing states this bias as an uncertainty and does not correct it.
- The daytime heating part of the correction is scaled by 0.6 before 2008. The range of that
  scale (0.4 to 1.0) is the stated uncertainty of the annual `NEE` of 2004-2007. The table of
  [Level 1.1](L1.1.md#known-limitations) gives it for each year. With the scale, the daytime flux of
  the growing seasons of 2004-2006 and of 2008-2009 is still about 180 to 220 gC m^-2^ per year
  above the LI-7200 years. No instrumental cause was found, and this difference is not corrected.
  Differences between years that are smaller than these are not resolved. If a result depends on
  the absolute sink strength, prefer the LI-7200 years.
- The nighttime partitioning fits `RECO` on measured `NEE` only, so the missing wet nights bias
  `RECO` and `GPP` low.
- Shortwave radiation was measured from 14 September 2005, so the daytime partitioning gives no
  result before that date ([Level 4.2](L4.2.md)). In 2005, most of the meteorological drivers are
  gap-filled.
- The LI-7500 record starts on 30 March 2004, so `NEE`, `LE` and `H` of January to March 2004 are
  fully gap-filled. Their `SW_IN` driver is unreliable in January 2004: it is about 2.7 times the
  mean January total (see [SW_IN](Meteo_Data_SW_IN.md)).

## Calibration of the LI-7500 in 2004-2010

This concerns `NEE` and `LE` of the LI-7500 in 2004-2010. Two sources show two calibration errors
of the LI-7500. The sources are the field checks in the fieldbook and a comparison of the mean
concentrations with reference records (scratch analysis of November 2026). The processing chain
corrects both errors from February 2006 on, before the open-path correction
([01_FPPC_IRGA75_OPEN-PATH_CORRECTION](notebooks/30_FLUX_POST-PROCESSING_CHAIN/IRGA75/01_FPPC_IRGA75_OPEN-PATH_CORRECTION_2004-2017_2019.html),
section "Calibration pre-correction"). The correction changes `FC`, `FH2O`, `LE`, `ET`, `H` and the
CO~2~ density together. The input values are kept in the columns ending in `_UNCAL`.

- **CO~2~ read too low** by about 6 ppm in 2004-2005, 21 ppm from 7 February 2006 to 25 September
  2007, and 44 ppm from 26 September to 19 December 2007. These dates are the dates of the field
  calibrations. The covariance is hardly affected. But the density (WPL) terms are too small, and
  on balance the CO~2~ flux shows too much uptake. The chain corrects the error from 7 February 2006
  to 16 May 2008. Over the measured half-hours, this raises the `FC` sum by 31 gC m^-2^ in 2006
  and 38 gC m^-2^ in 2007. The 6 ppm of 2004-2005 have no basis in the fieldbook and are not
  corrected.
- **H~2~O read about 30 % high** from May 2008 to December 2010. The chain divides the H~2~O flux
  of 16 May 2008 to 16 December 2010 by 1.3024, and corrects the density terms of the CO~2~ flux
  with it. `LE` of this period decreases by 12 to 16 W m^-2^ on average. With the corrected
  reading, the energy balance closure at summer midday in 2008-2010 falls from 1.10 to 0.93, which
  is the level of the other years. Before the correction, the CO~2~ flux of this period showed too
  little uptake, by about 0.5 µmol m^-2^ s^-1^ at summer midday. The correction lowers the `FC`
  sum over the measured half-hours by 22 to 31 gC m^-2^ per year in 2008-2010.

The size of the H~2~O error is not certain. From September to December 2010, the corrected H~2~O
flux in dry air is still 1.16 times that of the closed-path ISOFLUX LI-7200. After the calibration
of 16 December 2010, the ratio is 1.04
([Tests against closed-path references](L1.1_Reference_Tests.md#h2o-flux)). Either the error was
larger at the end of the period, or the autumn of 2010 is different. Three months of data cannot
decide this.

**Recommendation.** Keep both corrections. Check the size of the H~2~O gain of 2008-2010 against an
independent reference, for example the energy balance by season. The quantum cascade laser of
May-June 2008 cannot do this: it measured dried air and has no H~2~O channel
([Yearly Notes](Yearly_Notes.md#qcl-2008)).

Neither error explains the cold-night or the daytime biases described above.

## LE of the two gas analysers differs in humid and cold conditions

This concerns `LE` and `ET` across the change of gas analyser on 1 January 2016. In 2016-2017,
when both analysers ran, the open-path LI-7500 (`IRGA75`) measured a higher `LE` than the
enclosed-path LI-7200 (`IRGA72`). On the half-hours that both measured, it was about 9 % higher
overall. The difference increases with humidity (@tbl-le-ratio) and with cold. The ratio is 2.7
below 0 °C and 1.03 above 20 °C. The gap-filled `LE` of the parallel period is 20 % higher with
the LI-7500.

| relative humidity | `LE` `IRGA75` / `IRGA72` | closure `IRGA75` | closure `IRGA72` |
|---|---|---|---|
| below 60 % | 1.03 | 0.93 | 0.91 |
| 60-80 % | 1.05 | 0.90 | 0.88 |
| 80-90 % | 1.14 | 0.85 | 0.81 |
| 90-95 % | 1.47 | 0.80 | 0.69 |
| 95 % and above | 2.11 | 0.72 | 0.51 |

: Ratio of the `LE` sums of the two analysers on the half-hours that both measured after all
quality tests, and the daytime energy balance closure of each analyser, by relative humidity at
47 m. The closure is (`H + LE`) / (`NETRAD - G`) as a ratio of sums. Period: 11 January 2016 to
12 December 2017 ([overview of `ET`](notebooks/90_OVERVIEW/FLUX_ET.html)). {#tbl-le-ratio}

The likely cause is in the LI-7200, not in the open-path analyser. In the tube and cell of an
enclosed-path analyser, water vapour adsorbs on the walls. This adsorption damps the H2O
fluctuations, and the damping increases with humidity. The `IRGA72` runs correct for this effect
(Fratini et al. 2012). But such corrections are often not sufficient above about 90 % relative
humidity. Self-heating of the open-path analyser would bias its flux in the opposite direction.

The energy balance supports this cause (@tbl-le-ratio). In dry air, the closure is about the same
for both analysers. When humidity increases, the closure of the LI-7200 falls faster. At 99.5 %
relative humidity or more, it is 0.45 for the LI-7200 and 0.69 for the LI-7500. Thus at high
humidity, the `LE` of the LI-7500 is the more complete one.

What this means for the data:

- The `LE` and `ET` of the LI-7200 (FP2026.1, and the current processing from 2016) are likely too low in humid
  and cold conditions.
- In the merged record of the current processing, the step in `LE` and `ET` at 1 January 2016 is instrumental.
  The mean of the gap-filled `ET` is about 740 mm per year in 2004-2015 (LI-7500) and about 615 mm
  in 2016-2025 (LI-7200). The step is about -126 mm per year. Do not read this difference as a
  change of the ecosystem.
- `H` comes from the same sonic anemometer for both analysers and is homogeneous across 2016. In
  the overlap, the ratio of the two is 0.99. They agree to within 2 % in 2016 and 2017.

The `LE` of the two analysers is not homogenized in the current processing.

## Faulty sample flow of the LI-7200 in December 2022

From 5 to 20 December 2022, the logged sample flow of the LI-7200 was low and intermittent. From
8 to 19 December, it was mostly 0 to 3 l min^-1^. At this flow, ambient air does not flush the
measuring cell, as in the other flow faults of [Level 3.2](L3.2.md). The nighttime `NEE` that is
kept after all quality tests in this period is +5 to +16 µmol m^-2^ s^-1^ at about -8 °C. This is
far above a plausible winter respiration.

These values are still in FP2026.1. In FP2026.1, do not use the measured fluxes of the LI-7200 of
this period. The current chain removes `NEE` and `LE` from 5 December 17:15 to 20 December 11:15
(`TIMESTAMP_MIDDLE`).

The logged flow cannot be used to search for more faults in 2022. From March to November 2022, the
flow channel reads 0.0 while the fluxes are normal. This is a logging fault of the channel.

## Night-time NEE keeps rising above the USTAR thresholds

At the same air temperature, night-time `NEE` of both analysers continues to rise with `USTAR` up
to about 0.9 to 1.0 m s^-1^. This is well above the thresholds of both releases
([Level 3.3](L3.3.md)). It does not reach the plateau above the threshold that the USTAR filter
assumes. Two explanations are possible, and the tower data cannot separate them. One is that at
moderate turbulence, part of the respired CO2 still leaves the site without passing the sensor. The
other is that wind draws additional CO2 out of the soil and the litter.

The respiration of the daytime partitioning (`RECO_DT`, [Level 4.2](L4.2.md)) is not independent of
the threshold. Its temperature sensitivity comes from the night records above the threshold that
the chain applies. Thus `RECO_DT` moves with that threshold. At the current thresholds:

- for both analysers, night `NEE` divided by `RECO_DT` of the same half-hour reaches 1 at a `USTAR`
  of about 0.7 to 0.9 m s^-1^. From May to October, the ratio continues to rise to about 1.5;
- the nights kept at the median thresholds are 7 % (LI-7200) and 2 % (LI-7500) below `RECO_DT`;
- the two agree at 0.64 (LI-7200) and 0.46 m s^-1^ (LI-7500); for the LI-7200, this is near
  `CUT_84`.

With the thresholds of FP2026.1 in the chain, the kept nights agreed with `RECO_DT` near `CUT_16`.
Thus the comparison does not constrain the threshold.

Part of the high night `NEE` at high `USTAR` may be CO2 flushed out of the canopy air. When the wind
increases after calm hours, CO2 that collected in the canopy passes the sensor. @tbl-flushing compares
the nights after 3 calm hours (mean `USTAR` below 0.3 m s^-1^) with those after 3 windy hours
(above 0.7 m s^-1^).

| Analyser | `USTAR` (m s^-1^) | After calm hours | After windy hours |
|---|---|---|---|
| LI-7500 | 0.7 to 0.9 | 1.4 | 1.05 |
| LI-7500 | above 0.9 | 1.5 | 1.4 |
| LI-7200 | above 0.9 | 1.15 to 1.2 (moderately calm hours) | 1.1 |

: Night `NEE` as a multiple of `RECO_DT`, by the turbulence of the previous 3 hours. {#tbl-flushing}

For the LI-7500, the excess after calm hours appears from a `USTAR` of 0.7 m s^-1^. For the
LI-7200, it appears only above 0.9 m s^-1^, and not for the few records after the calmest hours.
From 0.5 to 0.9 m s^-1^, the night `NEE` of the LI-7200 is further below `RECO_DT` after calm hours.
The calm cases are few (11 to 75 half-hours in the calmest class). After sustained wind, an excess
over `RECO_DT` remains, and flushing does not explain it.

Right above the threshold, the kept night records after calm hours read low, not high. At the
`CUT_50` of the record of the site, they are 0.92 to 0.96 of `RECO_NT` (the respiration of the
nighttime partitioning). After mixed hours, they are 1.02 to 1.10. No release of stored CO2 shows
there.

The storage term does not capture this release. This is a known limitation. The storage term of
[Level 3.1](L3.1.md) comes from the CO2 concentration at one height, 47 m. In the flush cases, CO2
that leaves the canopy air should make the storage term negative. But the storage term is not
clearly negative in these cases, and the flushed CO2 enters `NEE`.

Thus the measured night-time `NEE` and the night-time respiration depend on the threshold. A higher
threshold keeps only the windier nights, which have a higher `NEE`. The gap-filled nights and the
night-time partitioning follow these nights. The current chain uses the lowest defensible thresholds (the
moving point method). From the measured nights alone, the night-time respiration at the current
median thresholds is 26 % (LI-7200) and 20 % (LI-7500) higher than at the threshold of
FP2026.1. The `USTAR` uncertainty of [Level 4.1](L4.1.md), from the `CUT_16` and `CUT_84` series,
covers only part of this dependence.

::: {.callout-tip title="Notebook"}

[USTAR threshold detection](notebooks/30_FLUX_POST-PROCESSING_CHAIN/USTAR_THRESHOLD_DETECTION_2004-2026.09.html),
sections 4, 6, 9, 10 and 11

:::

## USTAR thresholds compared with FLUXNET

FLUXNET detects USTAR thresholds for each year with the method of @pastorello_fluxnet2015_2020. For
CH-LAE, the thresholds that FLUXNET detects change markedly after 2015 (@fig-ustar-fluxnet1). The
cause is not known. The change occurs at the same time as a change of gas analyser.

Until 11 January 2016, the fluxes come only from the open-path LI-7500. Two other analysers
measured beside it for limited periods: a quantum cascade laser in 2005 and 2008
([Yearly Notes, 2005](Yearly_Notes.md#qcl-2005), [2008](Yearly_Notes.md#qcl-2008)), and an LI-7200
from September 2010 to July 2011
([Yearly Notes](Yearly_Notes.md#li-7200-measurements-september-2010-to-july-2011)). They are not
part of the flux record. From 11 January 2016 to 12 December 2017, the two analysers ran in
parallel. From 14 December 2017, the fluxes come only from the enclosed-path LI-7200, except from
17 January to 20 March 2019, when the LI-7500 replaced it.

Thus before 2016, the threshold detection used LI-7500 `NEE`, corrected for self-heating in a
similar way to @kittler_high-quality_2017.

This dataset does not use the FLUXNET thresholds. It filters `NEE` at three constant thresholds for
each analyser ([Level 3.3](L3.3.md)). FLUXNET (ONEFlux v1.3) pools the moving point and the change
point methods. The current thresholds come from the moving point method only
(@tbl-ustar-fluxnet).

| Thresholds for half-hourly `NEE` | m s^-1^ |
|---|---|
| FP2026.1, LI-7200 (`CUT_50`) | 0.304 |
| Current processing, LI-7200 (`CUT_50`) | 0.526 |
| Current processing, LI-7500 (`CUT_50`) | 0.435 |
| FLUXNET, constant threshold (`CUT_REF`) | 0.43 |
| FLUXNET, per year (`VUT_REF`) | 0.23 to 0.35 until 2015, 0.46 to 0.60 from 2016 |

: USTAR thresholds of this dataset and of FLUXNET. The current thresholds are those applied in the
processing of 10 November 2026. {#tbl-ustar-fluxnet}

The two current sets differ because of the years that each record covers, not because of the
instruments. On the records that both analysers measured in 2016-2017, the method gives the same
`CUT_50` (0.311 and 0.301 m s^-1^). One set from the merged record of the site is computed but not
adopted ([Current processing](Current_Processing.md#applied-since-the-run-of-4-november-2026)).

The thresholds explain the differences in the annual sums from 2016. Before 2016, they explain only
part of the differences:

- **2016-2024, LI-7200.** At the current thresholds, the two products agree on average. Over
  2018-2024, the mean of this product is -32 gC m^-2^ per year. FLUXNET gives +3 (`VUT_REF`) and
  -48 (`CUT_REF`). The night sums are 844 and 830 gC m^-2^. Single years still differ by up to
  about 200 gC m^-2^. On the half-hours that both measured, the two agree.

  FLUXNET keeps 10 to 19 % of the nights as measured. This product keeps 15 to 25 % (28 to 43 %
  with the thresholds of FP2026.1). With the thresholds of FP2026.1, this product showed more net
  uptake than FLUXNET. The higher thresholds keep fewer and windier nights, with higher `NEE`, and
  remove most of this difference.
- **2005-2015, LI-7500.** FLUXNET shows more net uptake: -437 gC m^-2^ per year in 2007-2015
  against -138 here, and -141 against +116 in 2005-2006. The difference is at night. The night
  sums are about 680 gC m^-2^ here and 350 in FLUXNET. By day, the two agree. The difference comes
  from the different corrections of the open-path flux and from the low winter nights of FLUXNET.
  The threshold of this product is above the FLUXNET thresholds of these years, and this adds to
  the difference (see
  [Comparisons of the LI-7500 years](IRGA75_Comparisons.md#comparison-with-fluxnet)).

The same dependence shows within FLUXNET. Where the yearly thresholds of `VUT_REF` are below the
constant one (to 2015), `VUT_REF` gives more uptake than `CUT_REF`. Where they are above it (from
2016), it gives less uptake.

![USTAR thresholds detected by FLUXNET, based on data 2004-2023, from the file `FLX_CH-Lae_FLUXNET2015_AUXNEE_2004-2023_1-3.csv`.](images/USTAR_thresholds_from_FLUXNET_NEE_VUT_2004-2023.png){#fig-ustar-fluxnet1}

::: {.callout-tip title="Notebook"}

[USTAR threshold detection](notebooks/30_FLUX_POST-PROCESSING_CHAIN/USTAR_THRESHOLD_DETECTION_2004-2026.09.html),
section 7; [Sonic anemometer data](notebooks/90_OVERVIEW/Sonic_Anemometer.html)

:::

## Time shift in incoming shortwave radiation from 2022

From 2022 onwards, the daily cycle of incoming shortwave radiation at 47 m (`SW_IN_T1_47_1`) lags
behind potential radiation by a few minutes (@fig-phaseshiftfft-16-25). The shift is already in
the raw data, and no error was found in the processing. Its cause is not known. The product page
is [Incoming shortwave radiation at 47 m](Meteo_Data_SW_IN.md).

### Method

The shift was detected from the phase of the 24-hour component (FFT) of measured and potential
radiation on clear days. On these days, the measured radiation reached at least 70 % of the
potential. The 2016-2024 record has a median offset of +1.93 min. From 2022, the daily shifts are
larger.

### Checks of the processing

Each processing step was checked at the half-hour of 1 August 2022, 09:00 to 09:30
(@tbl-swin-checks). The value does not change through resampling, the change to the middle
timestamp, gap-filling or the merge with the flux data. Thus none of these steps causes a shift.
Air temperature at 09:15, averaged by hand from the 1-minute raw files, also matches.

| Stage | `SW_IN` (W m^-2^) |
|---|---|
| 1-minute raw values from 09:01 to 09:30, averaged by hand | 654.8015067 |
| Meteo screening, which reads the database and resamples to 30 minutes | 654.801507 |
| With the correction of negative nighttime values (an offset of about -10 W m^-2^), in the screening output and in the screened data downloaded from the database | 665.219439 |
| Offset correction run again on the merged record of all `SW_IN` sources | 664.929319 |
| At 09:15 after conversion to `TIMESTAMP_MIDDLE` for gap-filling, after gap-filling, and after the merge with the flux data | 664.929319 |

: Value of the half-hour of 1 August 2022, 09:00 to 09:30, at each processing stage. {#tbl-swin-checks}

The FFT analysis was also repeated on data from different stages. The results are identical for
the 1-minute raw file of August 2022 and for the 1-minute data downloaded from the database. The
median shift is 6.39 min at 30-minute resolution and 5.90 min at 1-minute resolution. The results
for July 2021 are also identical, at both resolutions.

![Time shift in incoming shortwave radiation, 2016-2024, from the phase of the 24-hour FFT component of measured against potential radiation, 30-minute data. Top: daily shifts with a 15-day rolling median, showing a lag from 2022. Middle: distribution of all shifts, median +1.93 min. Bottom: monthly distributions.](images/CH-LAE_2016-2024_phase_shift_fft_SWINvsSWINPOT.png){#fig-phaseshiftfft-16-25}

## GPP and RECO at high daytime temperatures

This concerns `GPP` and `RECO` of [Level 4.2](L4.2.md) in the current processing, from both partitioning methods
and both analysers. The numbers below are from the LI-7200, June to September 2016-2026.

`RECO` is not measured. Both methods model it from air temperature at 47 m with a Lloyd-Taylor
curve. The temperature response of this curve comes from the nights. The night-time method fits
the whole curve on night-time `NEE` and applies it to the daytime temperatures. `GPP` is then
`RECO` minus `NEE`. The daytime method fits the level of respiration on daytime data, but keeps the
temperature response from the nights.

Days are warmer than nights, so in warm hours the model is applied beyond the temperatures that it
was fitted on:

| Air temperature | Daytime half-hours warmer than every fitted night within ±7 days | Measured night-time `NEE` (µmol m^-2^ s^-1^) |
|---|---|---|
| 12-16 °C | 1 % | 6.65 |
| 16-20 °C | 6 % | 6.90 |
| 20-24 °C | 25 % | 5.99 |
| 24-28 °C | 52 % | 5.24 |
| 28 °C and above | 92 % | 4.27 (20 half-hours) |

: Share of the daytime half-hours warmer than the nights that the respiration model is fitted on,
and the mean measured night-time `NEE`, per class of air temperature. {#tbl-reco-extrapolation}

- **The modelled response to temperature is weak.** Between 10 and 20 °C, the fitted temperature
  sensitivity corresponds to a Q10 of 1.2 to 1.6 (night-time method) and 1.3 to 1.8 (daytime
  method).
- **The measured nights do not rise with temperature above 20 °C.** Measured night-time `NEE` is
  highest at 16-20 °C and lower in warmer nights. Most of the warmer nights are in July and August.
  In these months, the night-time method also fits a lower base level of respiration.
- **The model has no other driver.** At a fixed air temperature, modelled `RECO` is nearly constant
  through the day. Soil temperature (which lags behind air temperature), light (which lowers leaf
  respiration) and soil water enter only through the slowly changing base level. These limits
  suggest that in the warmest hours, modelled daytime `RECO` (and with it `GPP`) is too high, not
  too low. The size of this error is not known.

![Mean NEP and its partitioning into GPP and RECO per hour of the day, June to September
2016-2026, by air temperature. In the warmest hours, net uptake falls. Both methods assign the drop
to `GPP`, and modelled `RECO` stays nearly flat. Drawn by the notebook
[`NEP_DIURNAL_BY_TA_IRGA72`](notebooks/95_DOCS_FIGURES/NEP_DIURNAL_BY_TA_IRGA72.html).](images/NEP_IRGA72_diurnal_by_TA.png){#fig-reco-by-ta}

What this means for the data:

- For responses to heat, use `NEE` (or `NEP`). It is measured, or gap-filled from measured
  half-hours.
- `GPP` and `RECO` above about 24 °C are model results outside the fitted range. A difference of
  `RECO` between temperature classes is a property of the model, not a measured response.

## Uncertainty of the annual NEE sums

This concerns the annual and multi-year `NEE` sums of the current processing. There, the mean
of the gap-filled `NEE` (`CUT_50`) is +38 gC m^-2^ per year in 2004-2015 (LI-7500) and
-23 gC m^-2^ per year in 2016-2025 (LI-7200). The sum over 2004-2025 is about +230 gC m^-2^. The
record is close to neutral. The sign of the budget is not resolved, because each of the open points
below is as large as the annual sums or larger.

### Effect of the processing steps on the LI-7500 years

| Step | Mean, 2004-2015 | Range of the years |
|---|---|---|
| Density (WPL) correction, [Level 1](L1_EddyPro_Settings.md) | +1315 | +1030 to +1742 |
| Heating term of [Level 1.1](L1.1.md), day | +575 | +307 to +762 |
| Quality flags of [Level 2](L2.md), including the AGC test | +188 | +34 to +409 |
| `USTAR` filter at `CUT_50`, [Level 3.3](L3.3.md) | +143 | +69 to +235 |
| Wet-night fill instead of XGBoost alone, [Level 4.1](L4.1.md) | +92 | +35 to +160 |
| Heating term of Level 1.1, night | +65 | +23 to +126 |
| Storage term, [Level 3.1](L3.1.md) | +13 | -5 to +39 |
| `NEGNIGHT` and `NEGNIGHTS`, [Level 3.2](L3.2.md) | +10 | +1 to +35 |
| Periods removed by hand (2004, 2013, 2014) | +9 | -12 to +87 |
| `HAMPEL_2` | -23 | -48 to +1 |
| WPL thermal term of Level 1.1 | -43 | -228 to +71 |
| High-frequency spectral correction | -68 | -79 to -53 |
| Absolute limits (`ABSLIM`) | -141 | -445 to +38 |
| **Annual `NEE`** | **+38** | **-41 to +271** |

: Effect of each step on the annual `NEE` of the LI-7500, in gC m^-2^ per year, `CUT_50`. Positive
values move `NEE` towards a source. Additive corrections: the mean change per half-hour on the
measured records, day and night separately, times the number of day and night half-hours of the
year. Storage: the annual sum. Filters: the gap-filled value minus the removed value, summed over
the removed records. The steps overlap and do not add up to `NEE`. Scratch analysis of November
2026; a notebook is to follow. {#tbl-nee-steps}

An open-path analyser requires the density correction, and its size here is usual. Of the
corrections with an uncertain size, the daytime heating term is the largest.

### Open points, by size

- **The `USTAR` threshold.** Night `NEE` continues to rise above the thresholds
  ([see above](#night-time-nee-keeps-rising-above-the-ustar-thresholds)), so the threshold sets the
  night total. `CUT_16` to `CUT_84` span about 160 gC m^-2^ per year for the LI-7500 and about 80
  for the LI-7200. Summed over 2004-2025, they span -1370 to +1330 gC m^-2^, against +230 at
  `CUT_50`. The tower data cannot resolve this point, because the storage term comes from one
  height and advection is not measured.
- **The daytime flux of 2004-2009.** The daytime heating part is scaled by 0.6 before 2008, with
  0.4 to 1.0 as the stated range ([Level 1.1](L1.1.md#known-limitations)). The mean daytime bias of
  the half-hourly flux against the reference analysers points to different scales in the two
  campaigns. The scale is about 0 in October 2005 (85 half-hours) and about 1.3 in 2008
  (176 half-hours), each with a standard error of about 0.15. Against the LI-7200 in 2016-2017,
  where it is in sample, the scale is 0.95. The October 2005 value is below the stated range.

  `NEE` changes approximately linearly with the scale. Thus a scale of 0 would lower the annual
  `NEE` of 2004-2007 by about 320 to 410 gC m^-2^ per year. A scale that decreases with incoming
  shortwave radiation was tested, and the data do not support it. It biases the LI-7500 by -2 to
  -3.5 µmol m^-2^ s^-1^ above 300 W m^-2^ in 2008 and in 2016-2017. Outside data are necessary to
  find whether the forest took up less CO2 in these years
  ([Comparisons of the LI-7500 years](IRGA75_Comparisons.md#what-this-means)).
- **The nights of the LI-7500.** Over the full period from 11 January 2016 to 12 December 2017, the
  sum of the nighttime `NEE` of the LI-7500 is 290 gC m^-2^ below that of the LI-7200. Two causes
  are identified. First, the temperature model of the wet-night fill is fitted on dry nights. It
  also falls 1.3 to 2.4 µmol m^-2^ s^-1^ below the measured LI-7200 nights with a wet LI-7500
  window (AGC of 56.25 or more). Second, the LI-7500 threshold admits nights at a `USTAR` of 0.435
  to 0.526 m s^-1^ that are about 1.2 µmol m^-2^ s^-1^ below that model.

  The LI-7200 thresholds, applied to the LI-7500, raise the annual `NEE` of 2004-2015 by about
  55 gC m^-2^ per year. A seasonal factor for wet-window nights, fitted on the overlap, raises it by
  about 125. Neither change is adopted yet. See also
  [Nighttime NEE of the LI-7500 is too low on cold and humid nights](#nighttime-nee-of-the-li-7500-is-too-low-on-cold-and-humid-nights).
- **Calibration of 2004-2010.** This error is not corrected. Its effect is +11 to +55 gC m^-2^ per
  year in 2004-2007 and -27 to -38 in 2008-2010
  ([see above](#calibration-of-the-li-7500-in-2004-2010)). The density correction uses the air
  temperature of the LI-7500 thermistor, which reads about 2 K high at night. Thus `FC` is about
  1 % low in magnitude. This also applies to the LI-7200 runs up to `2018_1`
  ([EddyPro settings](L1_EddyPro_Settings.md#settings-that-differ-between-the-gas-analysers)).
- **The LI-7200 years.** The period from 10 January to 20 March 2019 is gap-filled
  ([see above](#no-measured-h-from-10-january-to-20-march-2019)). 2017 is the largest annual source
  of the LI-7200 years (+211 gC m^-2^). This year was not examined further.
- **A combined uncertainty per year is not yet given.** [Level 4.1](L4.1.md) gives the random and
  the `USTAR` uncertainty. The uncertainties of the Level-1.1 correction, of the daytime scale and
  of the night treatment are not combined with them yet.

What this means for the data:

- The current processing cannot show whether the forest was a net sink or a net source over
  2004-2025. Interannual differences within the record of one analyser are better constrained than
  the absolute sums.
- Independent data would narrow the two largest points. These data are biometric and inventory
  data (@etzold_carbon_2011), a CO2 profile at the tower, and the LI-7200 data of December 2010 to
  June 2011. These LI-7200 data were not found (see [Yearly Notes](Yearly_Notes.md)).

## Corrected in the current processing

The current processing corrects two problems of earlier processing versions of the LI-7500 record:

- **Clock shift of July 2013.** The names of the raw files of 6 to 12 July 2013 are 7 hours late.
  Before post-processing, the flux records of this week are moved back by 7 hours. On 12 July 2013,
  the period from 13:15 to 19:45 has no flux. See
  [Yearly Notes, 2013](Yearly_Notes.md#shifted-timestamps-in-july-2013).
- **`VPD` as a driver of the Level-1.1 correction.** The correction is now fitted without `VPD`,
  because the humidity probes before and after 2016 differ near saturation. With `VPD`, the cold
  nights of 2004-2015 were corrected too little. See [Level-1.1](L1.1.md).

## References

::: {#refs}
:::
