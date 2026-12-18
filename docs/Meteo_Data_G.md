# Soil heat flux at the forest floor

Half-hourly soil heat flux from the three Hukseflux HFP01 plates of the `FF1` forest-floor station
at CH-LAE, September 2004 to September 2026. The file is `11_METEO_G_FF1_2004-2026.09` (parquet and
CSV). It has **386,832 records** on a continuous 30-minute index, `TIMESTAMP_MIDDLE` (middle of the
half-hour), in local time (UTC+01:00, no daylight saving). The index runs from 2004-09-07 00:15 to
2026-09-30 23:45.

The index begins in September 2004 because the plate record begins then. 2026 holds January to
September only. Values are in **W m^-2^**, and **positive means heat that moves down into the
soil**.

The series runs to 30 September 2026. Its part of the
[merged meteo product](notebooks/10_METEO/30_PRODUCTS/99_METEO_MERGED_2004-2026.09.html) also
runs to that date. [FP2026.1](Dataset_Versions.html) is already released. It contains the series
only to 31 December 2025 and is `NaN` from 1 January 2026. The current processing, which is not released, contains it to
30 September 2026. The releases and the merged product contain the reconciled column `G_FF1_0.05_HOMOGENIZED`
and its `NPLATES` flag, not the three plate columns.

The [interactive dashboard](dashboards/METEO_G_dashboard.html) gives a summary of the reconciled
column (coverage, provenance, seasonality, distributions, extremes and trends). It still uses the
2004-2025 version of the product and ends in December 2025. Only the notebook shows the three plate
columns.

Notebooks:

- [`11_METEO_G_FF1`](notebooks/10_METEO/30_PRODUCTS/11_METEO_G_FF1_2004-2026.09.html) builds the
  product. It separates the acquisition changes from the field renames in the database. It tests
  the declared depth, derives the scale correction and measures what remains after the correction.
- The screening notebooks of the two plates that are still in use after the 2021 rebuild: plate 1
  ([2021-2025](notebooks/10_METEO/20_SCREENING/G/G_FF1_0.05_1_2021-2025.html),
  [2026](notebooks/10_METEO/20_SCREENING/G/G_FF1_0.05_1_2026.09.html)) and plate 2
  ([2021-2025](notebooks/10_METEO/20_SCREENING/G/G_FF1_0.05_2_2021-2025.html),
  [2026](notebooks/10_METEO/20_SCREENING/G/G_FF1_0.05_2_2026.09.html)). In 2021-2025 they apply
  each plate's absolute limits to the raw record. In 2026 they apply rolling outlier tests and no
  absolute limit.
- [`10_METEO_TS_FF1`](notebooks/10_METEO/30_PRODUCTS/10_METEO_TS_FF1_2004-2026.09.html) and
  [`09_METEO_SWC_FF1`](notebooks/10_METEO/30_PRODUCTS/09_METEO_SWC_FF1_2004-2026.09.html) are the soil
  temperature and soil water content of the same profile. The depth test and the storage-term
  estimate use them. They give no values to this product.
- [`Meteo_Product_Chain`](Meteo_Product_Chain.html): where this product sits in the chain.

::: {.callout-important title="Which column to use"}

The record spans three acquisition setups. **Their boundaries are not the dates on which the
fields were renamed in the database.** The measurement changes at the March/April 2012
reconfiguration of the forest-floor logger and at the March 2021 logger-box rebuild. The field
names change at the end of 2011 and at the 2021 rebuild.

- Within one setup, use `G_FF1_0.05_1`, `_2` or `_3`. These are the values that each plate
  recorded.
- Across the 2012 or 2021 boundary, use `G_FF1_0.05_HOMOGENIZED`. Read
  [The reconciled column](#the-reconciled-column) first. The column is the average of **two**
  plates. Before the average, each earlier setup is put onto the scale and zero point of the
  current setup. It is a derived estimate, not a measurement.
- **Exclude source flags `4` and `5`** from all calculations. Flag `4` marks 519 records of the
  2012 reconfiguration itself. Flag `5` marks 18,911 records in which a plate read with reversed
  sign. Neither is on the scale of any setup.

**Nothing is gap-filled.** A missing record is `NaN`, never `0`. For a signed flux, `0` means that
no heat crossed the plate. **Heat storage in the soil above the plates is not added.** Thus an
energy-balance closure computed from these columns is a closure at 0.05 m, not at the surface.

:::

## Columns

The file has eight columns: a value and a source flag for each of the three plates, then the
reconciled column and its plate-count flag. `<n>` is one of `1`, `2`, `3`.

: Columns of `11_METEO_G_FF1_2004-2026.09`. {#tbl-g-cols}

| column | unit | description |
|---|---|---|
| `G_FF1_0.05_<n>` | W m^-2^ | Soil heat flux as the plate recorded it, screened. No scale correction. |
| `FLAG_G_FF1_0.05_<n>_SOURCE` | - | The acquisition setup that produced the value. |
| `G_FF1_0.05_HOMOGENIZED` | W m^-2^ | The mean of plates `1` and `2`, each put onto the scale and zero point of the current setup. A derived estimate. |
| `FLAG_G_FF1_0.05_HOMOGENIZED_NPLATES` | - | How many of these two plates went into the mean: `0`, `1` or `2`. |

A plate has a value exactly where its source flag is greater than `0`. The reconciled column has a
value exactly where `NPLATES` is greater than `0`.

### `FLAG_G_FF1_0.05_<n>_SOURCE`

The codes name the **acquisition state**, not the field name under which the record is stored.
Codes `1`, `2` and `3` are measurements in a settled setup. Codes `4` and `5` are measurements that
belong to no setup. Code `0` is no measurement.

: Source codes and their record counts per plate. {#tbl-g-source}

| code | acquisition setup | plate 1 | plate 2 | plate 3 |
|---|---|---|---|---|
| 0 | no measurement: a gap, or after this plate was removed | 16,655 | 21,808 | 112,173 |
| 1 | original forest-floor acquisition, screened with the MeteoScreeningTool | 115,738 | 101,558 | 120,055 |
| 2 | the same station after the 2012 reconfiguration, MeteoScreeningTool | 154,604 | 152,837 | 154,604 |
| 3 | after the March 2021 logger-box rebuild, screened with diive | 95,515 | 95,519 | 0 |
| 4 | the 2012 reconfiguration itself: recorded, but on neither setup's scale | 0 | 519 | 0 |
| 5 | the plate read with reversed sign | 4,320 | 14,591 | 0 |

Code `1` runs from the start of the record to 2012-03-22 08:45. Code `2` runs from
2012-04-12 13:45 to 2021-03-24 09:45. Code `3` runs from 2021-03-26 15:15 to the end of the record.
Plate 3 was removed at the rebuild. It has no code `3`, and its flag is `0` from then on because
there is no instrument.

Code `5` marks three periods, all in the original acquisition (see
[Plates with reversed sign](#plates-with-reversed-sign)).

### `FLAG_G_FF1_0.05_HOMOGENIZED_NPLATES`

: How many plates give each record of the reconciled column. {#tbl-g-nplates}

| code | meaning | records | share |
|---|---|---|---|
| 0 | neither contributing plate had a usable value | 20,971 | 5.4 % |
| 1 | one of the two: the other has a gap, or its record belongs to no setup | 15,951 | 4.1 % |
| 2 | both plates | 349,910 | 90.5 % |

The count never reaches `3`, because plate 3 is excluded from this column over the whole record
(see [The reconciled column](#the-reconciled-column)).

## Coverage

: Coverage and range of each exported column over the full index, 2004-09-07 to 2026-09-30, in
W m^-2^. Mean and sd are over the complete years to 2025. {#tbl-g-cov}

| column | coverage | range | mean | sd |
|---|---|---|---|---|
| `G_FF1_0.05_1` | 95.7 % | −90.7 to 84.1 | −1.33 | 5.99 |
| `G_FF1_0.05_2` | 94.4 % | −84.5 to 129.3 | −1.26 | 5.78 |
| `G_FF1_0.05_3` | 71.0 % | −65.9 to 100.6 | −5.03 | 9.93 |
| `G_FF1_0.05_HOMOGENIZED` | 94.6 % | −80.6 to 45.6 | −0.37 | 5.15 |

Plate 3 has the lowest coverage because it has no instrument after March 2021. Its mean is
furthest from zero because its zero point drifted. Apart from this, the plates fail together,
because they share a logger, a power supply and a data bus. The three longest interruptions are
station outages in which no plate measured:

- **92.9 days from 10 March 2009**;
- **82.9 days from 6 March 2010**;
- **62.9 days from 18 May 2007**.

Across the three plate columns, 31 gaps are longer than five days. In the early era, the
forest-floor logger used a battery. Thus a flat battery or a slipped fuse stopped the whole
station.

In January to September 2026, both plates measured 12,867 of 13,104 half-hours (98.2 %). The only
gap longer than a day is a station outage from 29 June 05:15 to 4 July 00:45 (4.8 days), at both
plates. The maintenance record files it under both plates.

***

## Three setups, two renames

The field names in the database and the hardware history of the station change on different
dates.

: Field renames in the database. {#tbl-g-renames}

| event | when |
|---|---|
| `G_FF1_0.05_*` becomes `G_FF1_0.025_*`, at half the declared depth | 2011-12-31 23:45 |
| `G_FF1_0.025_*` becomes `G_FF1_0.05_*` again | 2021-03-26 |

: Acquisition setups. These are what the source flag names. {#tbl-g-setups}

| setup | flag | period | plates | screening |
|---|---|---|---|---|
| original forest-floor acquisition | 1 | 2004-09-07 to 2012-03-22 08:45 | 3 | MeteoScreeningTool |
| reconfigured acquisition | 2 | 2012-04-12 13:45 to 2021-03-24 09:45 | 3 | MeteoScreeningTool |
| after the logger-box rebuild | 3 | from 2021-03-26 15:15 | 2 | diive |

The values run through the end-of-2011 rename without a step. The measurement changed **102 days
later**. At that time, the forest-floor logger was reconfigured over several visits in March and
April 2012, and a new program with corrected multipliers and offset was uploaded. The source flag
follows the reconfiguration. @tbl-g-renames gives the field name under which a record was stored.

During the reconfiguration, plate 2 recorded 519 half-hours with daily means of +19.3 to
+34.7 W m^-2^. This is not soil heat flux at 5 cm. These records are exported with their values
and carry flag `4`. They enter no fit and not the reconciled column.

At the 2021 rebuild, the earlier record ends on 2021-03-24 09:45, and the diive record begins on
2021-03-26 15:15. The 2 days and 5.5 hours between them are left as a gap.

## Plates with reversed sign

Three times in the original acquisition, a plate reversed its sign and continued to record. The
values stay ordinary in size and keep a daily cycle, so limit tests pass them.

Heat moves into the soil around midday and out of the soil at night. Thus the mean day of a plate
must be higher at midday than at night. The product checks this for each plate and calendar month
separately. Twelve plate-months fail, the weakest at −1.16 W m^-2^. The other 691 outside the three
periods are all above −0.34 W m^-2^. All 18 plate-months of 2026 pass, at +1.16 to +6.81 W m^-2^.

: The three periods in which a plate read with reversed sign. All carry source flag `5`. {#tbl-g-reversed}

| plate | from | to | records | midday minus night |
|---|---|---|---|---|
| 1 | 2004-12 | 2005-02 | 4,320 | −2.35 to −6.85 W m^-2^ |
| 2 | 2004-12 | 2005-02 | 4,320 | −3.70 to −10.43 W m^-2^ |
| 2 | 2011-06 | 2011-12 | 10,271 | −1.16 to −6.17 W m^-2^ |

The check reads each plate on its own. In the winter of 2004/2005, two of the three plates were
reversed at the same time. A comparison against the other plates would thus have marked plate 3,
the correct one, as the outlier.

The periods are whole calendar months. Plate 2 reverses within one half-hour, on 2011-06-16
between 09:15 and 09:45. At that time it steps by −17 W m^-2^, while plate 1 does not move. The
month of the change is excluded with the rest.

**The values are not negated.** Negated, these periods are 4.4 to 13.2 W m^-2^ away from the
readings of the same plate in the same calendar months of the nearest unaffected years of the same
setup. For example, over July to December 2011, plate 2 as measured is at −8.4 W m^-2^, near
plate 1 at −9.0. Negated, it would be +8.4, but the plate usually reads about −4.8. A swapped wire
negates cleanly. A wrong multiplier and offset in the logger program do not, and the maintenance
record shows their correction in 2012.

To remove the offset also, it would be necessary to fit the plate to a neighbour without an
independent reference. Thus the records are excluded from every fit, every per-setup statistic and
the reconciled column. As a result, the reconciled column is based on plate 1 alone in the second
half of 2011 and **has no value in the winter of 2004/2005**.

## The declared depth, and the 2012 change

The database declares the plates at 0.025 m between 2012 and 2021. This would mean that they were
buried again at half the depth. A daily temperature wave becomes weaker and later with depth. Thus
a plate moved to 0.025 m should show a daily amplitude about 1.28 times larger and a peak about
0.95 h earlier. Neither is seen: across the two setups, the mean amplitude ratio is **0.47** and
the peak moves **2.8 h later**. A change of depth cannot produce either sign, so the product
treats the plates as at 0.05 m throughout.

The cause of the 2012 change is not identified. The maintenance record points to the corrected
multipliers in the new logger program. It is also possible that a plate was disturbed while the
wiring was redone.

**The sign convention held across both boundaries.** If the reversed periods are not included,
every plate in every setup reads higher in the afternoon than before dawn, by 1.1 to
11.1 W m^-2^. Thus no plate was rewired backwards at a boundary.

**The forest-floor rewiring of 25 June 2015** stepped soil water content by about 3.9 % VWC, but
left no measurable trace here. Across that date, the change in the spread of each plate stays
within what late June usually shows. The comparison is based on twelve to eighteen years, 2026
included. It is one-sided: a rewiring would raise the spread, not lower it. Thus the date is
unremarkable, but not cleared.

***

## The reconciled column

`G_FF1_0.05_HOMOGENIZED` lets an analysis cross the 2012 and 2021 boundaries. It is the mean of
plates 1 and 2. Before the mean, each earlier setup of the two plates is put onto the scale
**and** the zero point of the diive setup. The diive setup is the reference because it is current
and its annual means are within a few tenths of a W m^-2^ of zero.

The correction has two terms, applied in this order.

1. **A multiplicative gain per calendar month** puts the amplitudes of the three setups onto one
   scale. It is fitted on the within-month spread. The within-month spread of the original
   acquisition is 1.3 to 1.9 times that of the reference setup. The within-month spread of the
   reconfigured acquisition is about 40 % of it. The gains are from 0.37 to 1.02 for the original
   acquisition and from 1.50 to 3.05 for the reconfigured acquisition.
2. **One additive constant per plate and setup** sets the zero point. It is fitted after the gain,
   on the season-matched level of the gained series. Over a full year, the soil returns to
   approximately its start temperature. Thus the flux at a few centimetres must average near zero.
   The reconfigured and diive setups meet this to a few tenths of a W m^-2^. The original
   acquisition is 3.1 to 3.8 W m^-2^ below the reference at both plates. The constants are −1.48
   and −1.67 W m^-2^ for the original acquisition and +0.13 and +1.17 W m^-2^ for the
   reconfigured acquisition. They are smaller than these level differences, because the gain
   (applied first) also moves the mean.

Both terms are fitted on climatology alone, over the complete years to 2025. No service measures
soil heat flux at this plot. The setups do not overlap by a single half-hour, and all three plates
change together at both boundaries. Only the near-zero annual mean connects the additive term to
something outside the record. The gain has no such anchor.

The 2026 records belong to the reference setup, which neither term changes. Thus in 2026 the
reconciled column is the mean of the two plates as measured.

**What remains.** The season-matched level of the reconciled column steps by **+0.47 W m^-2^ at
2012 and −0.03 W m^-2^ at 2021**. The same statistic at 33 dates inside a single setup moves by
0.42 W m^-2^ in the median and up to 1.17 W m^-2^. Thus both boundaries are within the ordinary
variation. But this test cannot detect a step smaller than 1.17 W m^-2^. With the gain alone, the
2012 boundary failed the same check.

## The storage term above the plates

A plate at 0.05 m measures the heat that crosses that depth. The soil above the plate stores and
releases heat that the plate does not see. This product exports the plate flux only. The notebook
estimates the storage term but does not add it. The estimate uses soil temperature and soil water
content at 0.05 m (products `10` and `09`). It also uses a literature value for the dry heat
capacity, because bulk density is not measured at this site. The notebook gives the estimate at
that value and at 30 % above and below it.

In the reference setup, the storage term has a spread of **2.36 W m^-2^ against 5.09 W m^-2^ for
the measured flux, about 46 %**. In the earlier setups, it is 2.06 times the measured flux
(reconfigured) and 3.37 times (original). These figures cover the complete years to 2025. These
ratios compare different instruments, because two quantities change at the setup boundaries: the
spread of the plates and the diurnal amplitude of the temperature reference. Use the value for
the setup you work in, not an average of the three.

The term averages near zero over a long record. Thus it changes the daily and seasonal course, not
the level. To add it correctly, a measured bulk density and a temperature above the plate are
necessary. Neither is available at this site.

**In 2026**, the problems of the soil temperature and soil water content products have an effect
only on this estimate, which is not exported. No exported column uses either product. In 2026,
the soil temperature at 0.05 m comes from the TEROS 12 throughout. It does not come from the two
Campbell 109 sensors whose daily amplitude rose. The 0.1 m sensor that drifted warm is not used.

The soil water content at 0.05 m ends on 26 September 2026, so the last days of September have no
estimate. Over January to September, the estimate covers 95 % of the plate records. Its spread is
0.43 times that of the plate flux, against 0.50 to 0.63 in the same months of 2022-2025.

## Known limitations

- **The plate columns are exported as recorded and step at the setup boundaries.** The correction
  is only in `G_FF1_0.05_HOMOGENIZED`. A mean or trend from a plate column across 2012 or 2021
  mixes three scales and three zero points.
- **Amplitudes are not comparable across 2011/2012 in any column.** At the 2012 acquisition
  change, the median daily amplitude of plates `_1` and `_2` falls by a factor of three to four.
  It falls from 8.4 and 10.3 W m^-2^ in 2011 to 2.6 and 3.3 in 2012 and 1.2 and 1.8 in 2013.
  Plate `_3` does not follow (15.7, 12.1 and 10.8 over the same years), so the change did not
  affect the three plates equally. The monthly gains do not repair it. The median daily amplitude
  of the reconciled column is 4.8 in 2011, 5.7 in 2012, 3.4 in 2013 and 5.5 in 2014. Levels can
  be used with care. Do not use amplitudes, variances or trends through this period. Do not
  compare the early years with the later ones on any of these. The cause is not known. The
  daily-record panel of the [dashboard](dashboards/METEO_G_dashboard.html) shows the effect.
- **The gain includes an unknown amount of climate.** The monthly gains were refitted on half the
  years of a setup and tested on the other half. They miss by up to 69 %, most in winter. Within
  one setup, they vary by up to a factor of two across the year. An instrument gain does not
  depend on the month. Thus the factors remove partly the difference between the years that each
  setup covers, not only the difference between the electronics. The monthly form is kept because
  a single gain would fit each month less closely. Which error is smaller is not measured. The
  additive constants behave as an instrument property should: in the same test, they are within
  0.42 W m^-2^ of the reference level.
- **A residual zero-point drift remains.** After correction, the annual means of the corrected
  setups still drift by up to 0.35 W m^-2^ per year. Over the original acquisition, the annual
  means of the reconciled column range from −1.07 to +0.96 W m^-2^, with a slope of
  −0.29 W m^-2^ per year. Interannual variability in the early years is a real signal plus this
  drift, and the product cannot separate them. A per-year offset was rejected. It would force the
  mean of every year onto the reference and remove all interannual signal.
- **Plate 3 is not corrected and its zero point drifts most.** It never reaches the reference
  setup, so no gain or offset can be fitted, and it is exported as measured. Its annual means fall
  steadily from −6.5 W m^-2^ in 2005 to −20.3 W m^-2^ in 2011, a trend of −1.76 W m^-2^ per year.
  This shows a degrading plate or wiring, not a soil that stores more heat each year. Do not use
  this column across the original acquisition. It is not part of the reconciled column.
- **Records with reversed sign are flagged, not repaired.** Plates 1 and 2 from December 2004 to
  February 2005, and plate 2 from June to December 2011, carry source flag `5`. They are exported
  with their values and excluded from every fit and from the reconciled column. Filter the flag
  out. Do not negate them, because the sign is only part of the fault (see
  [Plates with reversed sign](#plates-with-reversed-sign)). The reconciled column has no value in
  the winter of 2004/2005, because both of its plates were affected. All three periods are in the
  first years. This is one more reason to treat the early record as less well characterised.
- **The plates are not replicates.** They are metres apart under a deciduous canopy. When the
  leaves are off, a patch of sunlight can fall on one plate and not on another. That plate then
  reads several times higher. Differences between the plates show where the light fell.
- **Nothing is gap-filled.** There is no soil heat flux reference near this plot to fill from.
  The gaps are failed loggers, a flat battery and a rebuild, not weather.
- **The pre-2021 record was screened once, with the deprecated MeteoScreeningTool, and never
  re-screened.** The screening notebooks cover the current plates only. Where the raw 10-minute
  stream and the screened record overlap, they are identical. Thus that screening changed no value
  there. A plate that stopped responding but still reported plausible values would pass it. Only
  the comparison between plates could show that.
- **The two current plates were screened with different absolute limits in 2021-2025**: −20 to
  40 W m^-2^ for plate 1 and −25 to 999 W m^-2^ for plate 2. Neither limit was reached, so they
  removed no value. The threefold difference between the maxima of the two plates is a property
  of the plates. The difference will be important for a future record, because the gains are
  fitted on the within-month spread. A removed sunfleck lowers a spread, as a smaller flux would.
  The 2026 screening applies no absolute limit to either plate, only rolling outlier tests. No
  2026 value is outside the limits of 2021-2025, so those limits would have removed nothing.
- **2026 is a partial year and enters no fit.** It is counted in every coverage, gap and flag
  table. But the gains, the offsets and every per-setup statistic stop at the end of 2025, and
  2026 has no annual mean. Adding 2026 changed no value and no flag of 2004-2025, except one
  record, 2016-12-31 23:45. After a change of diive version, this record differs from the earlier
  version by at most 0.04 W m^-2^. In January to September 2026, the two plates agree as closely
  as in the same months of 2022-2025 (correlation 0.980, against 0.953 to 0.982). The ratio of
  their spreads rose in 2025, from 0.95 to 1.08 in 2022-2024 to 1.37, and stays at 1.37 in 2026.
  No maintenance entry explains it.
- **Sub-daily timestamps in August 2012 are uncertain.** A logger clock error that month is
  corrected in the tower products. These plates are on the forest-floor logger. There is no
  record of whether this logger had the same error. The daily cycle could only be aligned against
  a clock that this station does not share, so no shift is applied.
- **The site record before 2011 is not found by a date filter**, because it was pasted into the
  maintenance system as one entry. There is no site record for 2004 and 2005. The product
  notebook parses that entry separately. Statements about the first years are still based on
  less evidence than later ones.
