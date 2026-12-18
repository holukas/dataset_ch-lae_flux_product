# Outgoing shortwave radiation at 47 m

Half-hourly outgoing (reflected) shortwave radiation at 47 m on the CH-LAE tower, September 2005
to September 2026, exported as measured. The file is `12_METEO_SW_OUT_2005-2026.09` (parquet and
CSV). It has **368,976 records** on a continuous 30-minute index, from 2005-09-14 00:15 to
2026-09-30 23:45. The index is `TIMESTAMP_MIDDLE` (middle of the half-hour), in local time
(UTC+01:00, no daylight saving). The first measurement is at 2005-09-14 11:15. For 2026, the file
holds January to September only.

The series and its part of the
[merged meteo product](notebooks/10_METEO/30_PRODUCTS/99_METEO_MERGED_2004-2026.09.html) end on
30 September 2026. The released version [FP2026.1](Dataset_Versions.html) contains the series only
to 31 December 2025 and is `NaN` from 1 January 2026. The
[current processing](Current_Processing.md), which is not released, contains it to
30 September 2026.

The [interactive dashboard](dashboards/METEO_SW_OUT_dashboard.html) summarises coverage,
provenance, seasonality, distributions, extremes and trends. Its instrument card shows which part
of each year came from the CNR1, from the changeover window and from the CNR4. The dashboard still
uses the 2005-2025 version of the product and ends in December 2025.

Notebooks:

- [`12_METEO_SW_OUT`](notebooks/10_METEO/30_PRODUCTS/12_METEO_SW_OUT_2005-2026.09.html) builds the
  product. It merges the two screenings and shows that they are on one scale. It applies the 2012
  corrections and the correction for the nighttime offset. It also identifies the instrument and
  the conversion constant for each part of the record.
- `SW_OUT_T1_47_1`: the screening of the current era,
  [2020-2025](notebooks/10_METEO/20_SCREENING/SW_OUT/SW_OUT_T1_47_1_2020-2025.html) and
  [2026](notebooks/10_METEO/20_SCREENING/SW_OUT/SW_OUT_T1_47_1_2026.09.html). The 2026 screening
  applies no outlier test. It removes the nighttime zero offset, as the 2020-2025 screening does.
- [`01_METEO_SW_IN`](notebooks/10_METEO/30_PRODUCTS/01_METEO_SW_IN_2004-2026.09.html): the incoming
  channel of the same radiometer. `SW_OUT / SW_IN` is the surface albedo. It is the only diagnostic
  available for this product, and all albedo values below use it.
- [`Meteo_Data_LW_OUT`](Meteo_Data_LW_OUT.html): the outgoing longwave channel of the same
  instrument, with the same December 2021 boundary.
- [`Meteo_Product_Chain`](Meteo_Product_Chain.html): where this product sits in the chain.

::: {.callout-important title="One value column, and which flag matters"}

The file has **two** flags for one value column, because the record has two boundaries on
different dates.

- **`FLAG_SW_OUT_T1_47_1_INSTRUMENT` marks a real break.** The radiometer was replaced on
  14 December 2021. The two instruments convert this channel differently. Filter on this flag
  before you compare values across that date. Before you use December 2021 or early January 2022,
  drop code `2`: the weeks in which the logger still read the new instrument with the constant of
  the old instrument.
- **`FLAG_SW_OUT_T1_47_1_SOURCE` is provenance only.** It names the screening that produced each
  value. On two years of simultaneous records, the two screenings agree to 0.03 %. Thus, you can
  calculate trends and multi-year means across the boundary between them. For the same reason,
  there is **no `_HOMOGENIZED` column**.

**Nothing is gap-filled**, so the value column contains `NaN` and every non-null record is a
measurement. Nighttime values are exactly `0`. This is a physical value, not a gap.

:::

## What the values are

The values are **upwelling shortwave irradiance** above the canopy. The stand reflects
approximately a tenth of the incoming shortwave. Thus, the values are an order of magnitude smaller
than `SW_IN`. The daylight median is **22.3 W m^-2^**, the daylight mean is 32.6 W m^-2^, and the
largest half-hourly value is 236.2 W m^-2^. Over the whole record, including nights, the median is
0.2 W m^-2^.

Dividing by `SW_IN` gives the surface albedo. Over the 163,993 half-hours with an incoming flux
above 20 W m^-2^ and a measured reflected flux, the **median ratio is 0.112**. Thirty-five of them
(0.021 %) give a ratio above 1.05, and none of these is in 2026. They occur at low incoming flux,
and 28 of them are between December and March. Snow on the upward-facing sensor and a low sun are
the expected causes.

## Columns

: Columns of `12_METEO_SW_OUT_2005-2026.09`. {#tbl-swout-cols}

| column | unit | description |
|---|---|---|
| `SW_OUT_T1_47_1` | W m^-2^ | Outgoing shortwave radiation, as measured and corrected. Contains `NaN`; exactly `0` at night. |
| `FLAG_SW_OUT_T1_47_1_SOURCE` | - | Which screening produced the value. Defined at every record. |
| `FLAG_SW_OUT_T1_47_1_INSTRUMENT` | - | Which radiometer produced the value, and with which conversion constant. Defined at every record. |

There is **no `ISFILLED` flag**, because nothing is filled. `PA`, `LW_IN` and `LW_OUT` are exported
the same way.

### `FLAG_SW_OUT_T1_47_1_SOURCE`

: Screening codes and their record counts. Shares are of the 364,716 measured records. {#tbl-swout-source}

| code | meaning | records | measured | share |
|---|---|---|---|---|
| 0 | diive screening, from 2022 | 83,152 | 83,152 | 22.8 % |
| 1 | MeteoScreeningTool, to the end of 2021, shown to be on the same scale | 282,776 | 281,564 | 77.2 % |
| 2 | neither screening supplied this half-hour | 3,048 | 0 | 0 % |

Code `2` is not the same as a gap. A screening can supply a half-hour that this product then
removes, for example a record inside the 2012 fault windows. That half-hour keeps the code of the
screening and is `NaN`. Code `2` means that no screening ever supplied a value.

### `FLAG_SW_OUT_T1_47_1_INSTRUMENT`

: Instrument codes and their record counts. Shares are of the measured records. {#tbl-swout-instrument}

| code | meaning | period | records | measured | share |
|---|---|---|---|---|---|
| 0 | CNR4, this channel with its own constant of 14.38 µV/W/m^2^ | from 2022-01-07 | 82,944 | 82,864 | 22.7 % |
| 1 | CNR1, one constant of 10.03 µV/W/m^2^ for all four channels | to 2021-12-14 13:15 | 284,907 | 280,729 | 77.0 % |
| 2 | changeover: CNR4 installed, CNR1 constant still in the logger program | 2021-12-14 13:45 to 2022-01-06 23:45 | 1,125 | 1,123 | 0.3 % |

There is **no code for either 2016 date**. The tower logger was replaced in January 2016. In June
2016, a radiometer calibration factor was corrected. Neither change moved this channel (see
[The two 2016 dates](#the-two-2016-dates)).

## Coverage

Of the 368,976 records, **364,716 have a value (98.8 %)**. Most gaps are short. Of 452 gaps, 431
are one hour or shorter, and seven are longer than a day. January to September 2026 is 100 %
measured. Adding 2026 changed no value and no flag of 2005-2025.

: The five longest gaps. {#tbl-swout-gaps}

| from | to | days | cause |
|---|---|---|---|
| 2016-01-01 | 2016-01-21 | 20.6 | site-wide outage during the tower logger replacement |
| 2019-11-04 | 2019-11-19 | 15.8 | station outage |
| 2012-10-28 | 2012-11-09 | 13.0 | removed in this product: storm damage and stressed cables |
| 2012-07-29 | 2012-08-10 | 12.6 | removed in this product: tower power-supply failure |
| 2009-08-05 | 2009-08-15 | 9.8 | station outage |

Four years are below 98 % measured: 2012 at 92.7 %, 2016 at 94.3 %, 2019 at 95.7 % and 2009 at
96.9 %. The value for 2012 comes from this product. It removed 1,212 records inside the two
windows of documented logger-wide fault, as in notebooks `01` to `03` and `06`.

Two corrections change values:

- The **August 2012 clock error** is corrected by the same +15.5 h shift as the other tower
  variables. Unlike `LW_IN`, this variable can confirm the shift. Reflected shortwave follows the
  sun. Thus, its correlation with potential radiation shows if the block is on the solar clock.
- The **nighttime zero offset** is removed for each day over the whole record, because only the
  newer screening removed it. Without this step, the years to 2021 would have an offset that the
  years from 2022 do not have.

***

## The two screenings

The two screenings read different inputs. The MeteoScreeningTool read delivered CSV files, and the
diive screening reads the raw record. Thus, they could have converted the same voltages with
different constants. They overlap for two full years on the same instrument, so a direct
comparison is possible.

On 14,542 well-illuminated half-hours that both report, over 24 calendar months, the **factor
between them is 0.99970 (0.03 %)**. The ratio of their standard deviations is 0.99955. The
smallest conversion difference known at this site is 3.5 %, which is 118 times larger. Thus, the
product joins the two eras without rescaling and exports no `_HOMOGENIZED` column.

## The two 2016 dates

The tower logger was replaced in January 2016. In June 2016, a new logger program changed a
radiometer calibration factor from 10.03 to 12.83 µV/W/m^2^. Notebook `06` finds this change in
`LW_IN`. If that factor had reached the outgoing shortwave channel, the albedo would have stepped
by about 20 %. Only one of the two constants in the ratio would have changed.

The factor did not reach this channel. The season-controlled albedo moves by **−1.0 % across both
2016 dates**. A placebo pair of periods within the earlier era moves by −5.3 %. A factor change on
this channel alone would give −21.8 %. The record is homogeneous across both dates. The product
notebook asserts this, so a re-run that finds such a step fails and does not export it.

## The December 2021 radiometer exchange

The CNR1 was replaced by a CNR4 on 14 December 2021, and the conversion changed with it. The CNR1
logger programs convert all four channels with one constant. Thus, the logger converted at least
three of the four channels with a constant that is not their own. Each of the two shortwave
channels of the CNR4 has its own constant, and the two constants differ by 3.5 %.

**This product cannot determine the size of the resulting step.** The season-controlled albedo
differs by 4.2 % between the two instruments. However, the same statistic differs by 10.0 %
between two periods of the CNR4 era in which nothing changed. The growing-season albedo of the
stand varies from year to year by more than the instrument difference. Thus, the available years
cannot separate the channel mismatch of the CNR1 from this variation. Nothing
is corrected, because a correction needs the two detector sensitivities of the CNR1, which were
not recorded at this site.

These comparisons use the complete years to 2025 only. The April to September albedo of 2026,
**0.104**, is inside the range of the CNR4 years 2022-2025 (0.097 to 0.112).

Code `2` isolates the weeks between the installation of the CNR4 and the update of its constants
in the logger program. MeteoSwiss Lägern measures the incoming channel independently. Compared with
Lägern, the changeover window is **8.3 % away from an ordinary winter**. With the CNR1 constant
still in force, it would be 38.5 % away. These values are 2.1 and 7.5 interquartile widths of the
scatter between winters.

This result is evidence that the old constant was not in force. It does not prove that the window
is correct. Seven winters can rule out an error of tens of per cent, but not a small error. Also,
the test applies to the incoming channel, and the constant of that channel in the same program was
a different number. The window keeps its own code in both cases.

## Known limitations

- **The record is not homogeneous across 14 December 2021**, and the size of the step is not
  known. Filter on `FLAG_SW_OUT_T1_47_1_INSTRUMENT` before you compare values or albedos across
  that date. Treat any trend across it as containing an unquantified instrument change.
- **The 24 days of the changeover have an unverified conversion.** Code `2` marks them. The
  MeteoSwiss comparison is evidence against the old constant. It does not show which constant was
  applied.
- **The CNR1 era has an unquantified channel mismatch.** All four channels were converted with one
  constant, but each detector has its own factory calibration. Both shortwave channels were divided
  by the same number. Thus, the constant cancels in their ratio, and the albedo of the CNR1 era does
  not depend on the absolute scale. The real difference between the two detectors does not cancel:
  the reflected flux of that era, and its albedo, include the difference between the two
  sensitivities. This difference is a fixed scale error within the era, not a break, so it has no
  effect on comparisons within the era.
- **The series contains gaps and is not gap-filled.** Code that assumes a complete series will
  fail or propagate `NaN`. No other sensor measures what this canopy reflects. MeteoSwiss Lägern
  and NABEL measure incoming shortwave only, and the other outgoing shortwave sensor of the site is
  below the canopy. If you need a complete series, fill it downstream. Do not train one model
  across the December 2021 boundary.
- **There is no independent reference.** Every quantitative statement above uses the ratio to the
  incoming channel of the same instrument. This ratio cancels all effects that scaled both channels
  together (a supply voltage, a dirty dome). Thus, the ratio cannot detect such effects.
- **The 2012 windows were removed without evidence from this series.** They rest on the
  documented logger-wide fault, as in `01` to `03` and `06`. The albedo can detect a fault in the
  reflected channel alone. It cannot detect a fault that moved both channels of the instrument
  together, as a power-supply problem does.
- **Coverage counts nighttime zeros as measurements.** In the diive era, the screening set every
  nighttime value to zero, gaps included. This is physically correct. But from 2022, a nighttime
  record is a known value, not a delivered measurement. Thus, the coverage of those years is not
  strictly comparable with the coverage of the earlier era.
- **A candidate removal window in July 2024 is still in the data.** The screening notebook lists
  2024-07-14 to 2024-07-19 for removal, but the removal was not committed. Over the window, the
  albedo is 2.6 % below the surrounding weeks. This difference is within the scatter among those
  weeks, and the maintenance record names no fault in this channel. The window is not removed and
  not flagged. The screening notebook is to settle it.
- **The October 2010 rebuild of the MeteoSwiss Lägern station** changes nothing in this file.
  However, it steps the incoming shortwave of that station by about 5 %. A comparison of this
  product with Lägern across that date includes the step. The changeover test above uses only
  winters well after it.
