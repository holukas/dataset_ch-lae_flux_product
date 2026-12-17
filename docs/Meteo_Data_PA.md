# Air pressure at 47 m

Half-hourly atmospheric pressure at 47 m on the CH-LAE tower, September 2005 to September
2026, exported as measured. The file is `05_METEO_PA_2005-2026.09` (parquet and CSV). It has
**369,552 records** on a continuous 30-minute index `TIMESTAMP_MIDDLE` (middle of the
half-hour, UTC+01:00, no daylight saving), from 2005-09-02 00:15 to 2026-09-30 23:45.

The [interactive dashboard](dashboards/METEO_PA_dashboard.html) summarises the product on
one page. It is still built from the 2004-2025 version of the product. It ends in December 2025.

Method, evidence and checks:

- [`05_METEO_PA`](notebooks/10_METEO/30_PRODUCTS/05_METEO_PA_2005-2026.09.html): builds
  the product: unit harmonisation of the two screenings, 2012 corrections, identification
  of the barometer from the logger programs, the check of the absolute level against the
  barometric formula, and the two hardware boundaries.
- [Meteo Product Chain](Meteo_Product_Chain.html): no other meteo product is computed from
  this one.

::: {.callout-note title="One column, no flag, gaps left in"}

This product is not gap-filled. There is one value column and no flag column. About 1 % of
the record is missing. A non-null value is a measurement, and a `NaN` is a real gap.

The record changes level by about 0.09 kPa at the January 2016 acquisition change, but there
is no `_HOMOGENIZED` column. See [Known limitations](#known-limitations) for how to
handle this change.

:::

## Columns

: Columns of `05_METEO_PA_2005-2026.09`. {#tbl-pa-cols}

| column | unit | description |
|---|---|---|
| `PA_T1_47_1` | kPa | Atmospheric pressure at 47 m, measured and corrected. Gaps are `NaN`. |

The unit is **kPa**, the FLUXNET convention. The two loggers wrote different units, so the
database stores the two screenings as `kPa` before 2022 and `Pa` after. The notebook
harmonises the units from the magnitude of the data. It stops if the result does not agree
with the unit tag in the database. Measured values range from **89.45 to 95.54 kPa**, with a
median of 93.31 kPa.

## Coverage

**365,542 of the 369,552 records carry a value, 98.9 %.** The record begins on 2005-09-02,
when the archive of this logger begins. The barometer was already in service, but no
earlier data are kept. There is no `PA` for 2004 and the first eight months of 2005, and no
value is reconstructed. This product therefore starts later than `SW_IN`, `TA` and `PPFD_IN`.

There are 415 gaps. Of these, 399 are one hour or shorter. The longest is the 20.6-day outage
of January 2016, during which the tower logger was replaced.

: Years in which measured coverage is not near-complete. Every other full year of
2006-2025 is at least 99.3 % measured, and January to September 2026 is 100 % measured. {#tbl-pa-coverage}

| year | measured | why |
|---|---|---|
| 2005 | 99.4 % of 2 Sep to 31 Dec | the record begins on 2 September |
| 2009 | 97.0 % | a 9.8-day outage in August |
| 2010 | 98.9 % | outages |
| 2012 | 94.1 % | power-supply failure and storm damage |
| 2016 | 94.3 % | the January outage during which the logger was replaced |
| 2019 | 95.7 % | outages |

In 2012, a logger clock error shifted one block of August by 15.5 hours. This shift was
corrected. A failure of the tower power supply in late July and August left biased values.
Storm damage in late October and November did the same. Those periods were removed.

The removal windows come from the disagreement of this variable with the independent hut
barometer. They are therefore not exactly the same as the windows of `SW_IN`, `TA` and
`PPFD_IN`. Use the missing values of each product. Do not assume that the products exclude
identical periods.

## The sensor and its absolute level

The instrument is a **Vaisala PTB101B** barometer. Every logger program that measured it
converts its signal with the same multiplier and offset. These span 600 to 1060 hPa, the
range of that barometer. The programs are the six CR10X programs of 2004-2006 and the CR1000
program installed in January 2016. In twenty-one years, the maintenance record does not name
the instrument. As far as the record shows, the barometer was never replaced, calibrated or
cleaned, and it is not in the device inventory.

Pressure is the only meteo variable here whose **absolute** level can be checked against
physics, and it passes this check. The barometric formula predicts the difference between
this barometer and each reference. It uses the pressure, temperature and humidity of that
reference, and nothing is fitted to the tower data.

- With MeteoSwiss Lägern (2.5 km away at 845 m, about 110 m above the barometer), it places
  the barometer within 5 m of its nominal elevation.
- With the NABEL barometer at the hut, it places the barometer within 9 m. The two
  references agree with each other to 4 m.
- It reproduces the annual wave in the difference between two barometers at different
  heights: 89 Pa measured, 79 Pa predicted, correlation 0.98.

A unit error, a wrong offset or a lost factor of ten would fail this check by orders of
magnitude.

## The January 2016 acquisition change

The January 2016 acquisition change moved the level by about **0.09 kPa**. It is the only
hardware change in this record with a measurable effect.

The barometer and its conversion did not change, but the logger changed. The CR10X measured
the sensor single-ended, and the CR1000 measures it differentially. A single-ended
measurement includes any offset between the ground of the sensor and the ground of the
logger. A differential measurement does not.

Three barometers place the change on the tower. Both differences that include the tower move
across 2016, by -0.0884 and -0.0888 kPa. The difference between the two references moves by
-0.0001 kPa.

The barometric prediction shows which era is correct. Averaged over 2016 to 2025, the later
era agrees with the prediction against both references, and the earlier era lies about
0.1 kPa above it. Year by year, the departure of the later era from the prediction against
Lägern goes from +0.017 kPa in 2016 to -0.061 kPa in 2025 and -0.074 kPa in January to
September 2026 (the drift under [Known limitations](#known-limitations)). **The record before
21 January 2016 therefore reads approximately 0.09 kPa high.**

The 20.6-day outage that ends on 21 January 2016 contains the step. For this reason, the step
cannot be dated more precisely. The logger program on disk is dated 18 January 2016, and the
maintenance record names the same program file.

The December 2021 change of screening software has no effect on this series. The difference
against MeteoSwiss changes less across that boundary than in an ordinary year.

## Known limitations {#known-limitations}

- **The record is not homogeneous across 21 January 2016, and is not corrected.** Values
  before that date read approximately 0.09 kPa high. The product gives no homogenised
  column, for three reasons:
  - the step is one part in a thousand of the value (under ten metres of air), so air
    density and the flux quantities computed from it change by the same one part in a
    thousand;
  - a rescaled column would change the set of columns that this product and the merged
    product ship;
  - a residual drift of the same size (next point) would remain after any homogenisation.

  **For one absolute level across the whole record, subtract 0.09 kPa from the records
  before 21 January 2016.** Analyses within a year, and analyses of pressure changes instead
  of levels, are not affected.
- **A slow drift of about 0.1 kPa over twenty years cannot be attributed.** Apart from the
  two dated events, the difference between this barometer and MeteoSwiss Lägern falls by
  approximately 0.1 kPa across the record. Slightly more than half of that fall comes after
  mid-2018, when the second barometer at the site stops. After that, no third instrument can
  show which of the two barometers moves. The drift develops over years, so there is no
  boundary for a correction. The barometric formula cannot decide the question, because the
  formula is computed from the pressure of Lägern itself.

  January to September 2026 continues the drift. The difference against Lägern is 0.023 kPa
  below the same months of 2025. This is the largest year-on-year change since 2016. But it
  is below the 0.04 kPa at which the notebook counts an event.
- **The MeteoSwiss Lägern pressure changed level in October 2010.** The rebuild of the
  instrumentation of that station moved its radiation record. It also moved `PA_LAE_MS`, by
  approximately 0.06 to 0.07 kPa relative to both barometers at this site. This product
  never uses Lägern to correct a value. But **do not read a difference between this product
  and MeteoSwiss Lägern as evidence about the tower across that date.**
- **The NABEL hut barometer is not independent after July 2018.** The database series
  `PA_NABEL_H1_2_1` runs nominally to the end of 2018. But from 3 July 2018, its values
  repeat the tower series to five decimal places. The notebook truncates the reference
  at that date. Any other use of that series should do the same.
- **The record begins in September 2005.** The index of `SW_IN`, `TA` and `PPFD_IN` starts
  on 2004-01-01. When you join this product to one of them, expect a shorter series.
