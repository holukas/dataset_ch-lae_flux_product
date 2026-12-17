# Incoming shortwave radiation at 47 m

Half-hourly incoming shortwave radiation at 47 m on the CH-LAE tower, 2004 to September
2026, gap-filled to completeness. The file is `01_METEO_SW_IN_GAPFILLED_2004-2026.09`
(parquet and CSV). It has **398,832 records** on a continuous 30-minute index `TIMESTAMP_MIDDLE`
(middle of the half-hour, UTC+01:00, no daylight saving), from 2004-01-01 00:15 to
2026-09-30 23:45.

The [interactive dashboard](dashboards/METEO_SW_IN_dashboard.html) summarises the product
on one page. It is still built from the 2004-2025 version of the product. It ends in December 2025.

Method, evidence and checks:

- [`01_METEO_SW_IN`](notebooks/10_METEO/30_PRODUCTS/01_METEO_SW_IN_2004-2026.09.html):
  builds the product (merge of the two screenings, 2012 corrections, nighttime offset,
  gap-filling). It also shows that the record is homogeneous across both hardware changes.
- [`RADIATION_SENSOR_CONTINUITY`](notebooks/10_METEO/30_PRODUCTS/RADIATION_SENSOR_CONTINUITY.html):
  compares four radiation sensors and attributes each level change in the record to one
  instrument.
- [`METEO_SW_IN` overview](notebooks/90_OVERVIEW/METEO_SW_IN.html): the product year by
  year, 2004-2025.
- [Meteo Product Chain](Meteo_Product_Chain.html): `TA` and `PPFD_IN` use this product as
  a gap-filling driver.

::: {.callout-note title="One column, no homogenised variant"}

This series needs no homogenisation. Across the January 2016 acquisition change, the same
sensor was read with the same calibration. The December 2021 replacement of the radiometer
did not move the level. There is one value column and no `_HOMOGENIZED` column. From 2013,
the sensor slowly departs from its references. [Known limitations](#known-limitations)
describes this departure.

:::

## Columns

Every record carries a value, and the flag is defined at every record.

: Columns of `01_METEO_SW_IN_GAPFILLED_2004-2026.09`. {#tbl-swin-cols}

| column | unit | description |
|---|---|---|
| `SW_IN_T1_47_1_gfXG` | W m^-2^ | Incoming shortwave radiation, gaps filled. Complete, non-negative, exactly zero at night. |
| `FLAG_SW_IN_T1_47_1_ISFILLED` | - | Whether the value was measured, and if not, which method produced it. |

### `FLAG_SW_IN_T1_47_1_ISFILLED`

Filter on `== 0` for measured records. Every other code marks a filled value. Code `4` is
not used.

: Fill codes and their record counts. {#tbl-swin-isfilled}

| code | meaning | records | share |
|---|---|---|---|
| 0 | observed | 364,830 | 91.5 % |
| 1 | daytime gap, filled by the XGBoost model | 17,411 | 4.4 % |
| 2 | daytime gap, filled by the timestamp-only fallback model | 697 | 0.2 % |
| 3 | nighttime gap, set to zero | 15,894 | 4.0 % |

Code `3` is not an estimate: the sun is below the horizon and the value is zero. Codes `0`
and `3` together are 95.5 % of the record.

## Coverage

The tower measurement begins on **2005-09-14 11:15**, when the radiometer was wired to the
tower logger. All values before that time are modelled.

: Years in which measured coverage is not near-complete. Every other year from 2006 to
September 2026 is at least 95 % measured. {#tbl-swin-coverage}

| year | measured | why |
|---|---|---|
| 2004 | 0 % | before the radiometer was connected to this logger |
| 2005 | 30 % | the record begins on 14 September |
| 2012 | 93 % | logger clock error, power-supply failure and storm damage |
| 2016 | 94 % | the January outage during which the logger was replaced |

The 2012 losses had three causes. All affected periods were gap-filled.

- A logger clock error shifted one block of August by 15.5 hours. The shift was corrected.
- A failure of the tower power supply in late July and August left records that could not be
  repaired. These records were removed.
- Storm damage in late October and November had the same effect. Those records were also
  removed.

## How the gaps were filled

An XGBoost model fills the daytime gaps. The model is trained separately for **2004-2018** and
**2019-2026**. The split is where the NABEL sensor at 49 m on the same tower ends. Thus no
model is trained on one driver set and applied to the other.

| period | drivers |
|---|---|
| 2004-2018 | NABEL and MeteoSwiss Lägern (2.5 km away) |
| 2019-2026 | MeteoSwiss Lägern only, so the later fills depend on the more distant sensor |

Code `2` marks the half-hours where a driver was missing. Of its 697 records, 571 are in
January 2004, before the MeteoSwiss record begins. The drivers enter the model as measured
values, never gap-filled. Nighttime gaps are set to zero. A reference is used only as a driver.
It never replaces a measured value.

## Known limitations {#known-limitations}

- **The sensor reads about 3 % high relative to its references from 2013.** NABEL at 49 m,
  MeteoSwiss Lägern and the co-located PAR sensor all show this offset at the same time. The
  change is therefore in this radiometer. It develops over about three years, not at one date.
  The fieldbook records no maintenance or calibration of this radiometer between its
  installation in 2005 and its removal in 2021. The change is within the field uncertainty of
  a pyranometer of this class. It is **not corrected**, because there is no boundary at which
  to apply a correction and no known fault to justify one. Allow for a few per cent when you
  compare the middle of the record with its beginning.
- **The MeteoSwiss gap-filling driver changed level in October 2010.** `SW_IN_LAE_MS` is the
  only driver after 2018. It steps by about 5 % on 6 October 2010, when the radiation
  instrumentation of that station was rebuilt. Both tower radiation sensors and NABEL step
  against it together. The fills are not affected. A driver supplies the state of the sky,
  and a change of scale does not change that state. **Do not read a difference between this
  product and MeteoSwiss Lägern as evidence about the tower across that date.**
- **Nighttime values are exactly zero, not measurements.** The pyranometer has a small
  nighttime offset that drifts. This offset was removed for each day before gap-filling. For
  instrument noise or for the offset itself, use the screened database series.
- **2004 and most of 2005 are entirely modelled.** This period comes before the measurement
  starts. It is filled from NABEL and MeteoSwiss Lägern. It is the least constrained part of
  the record.
- **January 2004 is a model artefact and reads far too high.** The MeteoSwiss reference
  begins on 1 February 2004. For this reason, the timestamp-only fallback model (code `2`)
  fills every daytime half-hour of January 2004. This model uses the date and time but no
  measurement of the sky. The month total is 325 MJ m^-2^. This is about 2.7 times the mean
  January of 2005-2025 (119 MJ m^-2^), and twice the brightest of them (161 MJ m^-2^ in 2022).
  The month is **not corrected**. Exclude January 2004 from radiation totals, anomalies and
  rankings. `PPFD_IN` of the same month is filled the same way (see
  [Photosynthetic photon flux density at 47 m](Meteo_Data_PPFD_IN.html)).

## The hardware changes of 2016 and 2021

**The January 2016 acquisition change had no measurable effect on this series.** This page
records the change because the same changeover moved `TA_T1_47_1` by 1.3 °C. For `TA`, both
the sensor and its conversion changed. For shortwave radiation, neither changed.

- Every surviving logger program reads the same Kipp & Zonen CNR1 (serial number 020484) on
  a 25 mV differential channel. The multiplier is `99.7009` (the reciprocal of its
  sensitivity) and the offset is `0`. The programs are three CR10X programs of 2005-2006 and
  the CR1000 program installed at the changeover.
- Across 2016, every ratio among the three shortwave sensors changes less than in an
  ordinary year. The largest change, 1.4 %, is in the pair that does not include the tower.
- Notebook `01` asserts this on every run.

**The December 2021 replacement of the radiometer did not move the level either.** A CNR4
replaced the CNR1. The sensitivity of the CNR4 is 13.89 instead of 10.03 µV/W/m². The date is
the same as the change of screening software. Thus the two possible causes of a step cannot be
separated. But neither cause produces a step.
