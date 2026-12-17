# Incoming longwave radiation at 47 m

Half-hourly incoming (downwelling) longwave radiation at 47 m on the CH-LAE tower,
September 2005 to September 2026, exported as measured. The file is
`06_METEO_LW_IN_2005-2026.09` (parquet and CSV). It has **368,976 records** on a continuous
30-minute index `TIMESTAMP_MIDDLE` (middle of the half-hour, UTC+01:00, no daylight saving),
from 2005-09-14 00:15 to 2026-09-30 23:45. For 2026, the file holds January to September only.

The [interactive dashboard](dashboards/METEO_LW_IN_dashboard.html) summarises the product
on one page. It is still built from the 2004-2025 version of the product. It ends in December 2025.

Method, evidence and checks:

- [`06_METEO_LW_IN`](notebooks/10_METEO/30_PRODUCTS/06_METEO_LW_IN_2005-2026.09.html):
  builds the product: merge of the two screenings, 2012 corrections, identification of the
  instrument from the logger programs and the maintenance record, and the measurement of
  the calibration change described below.
- [`01_METEO_SW_IN`](notebooks/10_METEO/30_PRODUCTS/01_METEO_SW_IN_2004-2026.09.html): the
  shortwave channel of the same radiometer. It identifies the instrument and gives the date of
  its replacement. It also shows the effect of the January 2016 and December 2021 hardware
  changes on the shortwave side.
- [`02_METEO_TA`](notebooks/10_METEO/30_PRODUCTS/02_METEO_TA_2004-2026.09.html): the air
  temperature product, the only diagnostic driver of notebook `06`.
- [Meteo Product Chain](Meteo_Product_Chain.html): where this product sits in the chain.

::: {.callout-important title="The record changes level on 7 June 2016"}

This series is **not homogeneous**. Until 7 June 2016, the pyrgeometer signal was converted
with the calibration factor of the *pyranometer* in the same instrument: 10.03 instead of
12.83 µV/W/m². On that date, the logger program was corrected. All values recorded before that
date **read too low**.

The error is proportional to the difference between the value and $\sigma T_a^4$. It is
therefore largest under a clear sky and close to zero under low overcast. It is about
**8 W m^-2^ in the middle of the distribution and up to about 23 W m^-2^ on a clear, dry
night** (17 % of the nighttime difference before the change, at its median and at its 2nd
percentile).

The product gives no correction and no homogenised column (see
[Known limitations](#known-limitations)). Filter on `FLAG_LW_IN_T1_47_1_SOURCE` before
you compare the two eras. Treat any trend across mid-2016 as a trend that contains this change.

:::

## Columns

: Columns of `06_METEO_LW_IN_2005-2026.09`. {#tbl-lwin-cols}

| column | unit | description |
|---|---|---|
| `LW_IN_T1_47_1` | W m^-2^ | Incoming longwave radiation, as measured. Contains `NaN`. |
| `FLAG_LW_IN_T1_47_1_SOURCE` | - | Which instrument and which calibration factor produced the value. Defined at every record. |

There is **no `ISFILLED` flag**, because no value is filled. A non-null value is a
measurement, and a `NaN` is a real gap.

The values are **downwelling longwave irradiance** (median 316.15 W m^-2^, range 135.45 to
441.78 W m^-2^). The voltage of a pyrgeometer measures the net exchange between the sky and
the instrument body. At this site, this net exchange is roughly -50 W m^-2^. The downwelling
flux is that net signal plus the emission of the instrument itself. Every value already
includes that emission. If you read the raw converted voltage as the flux, the error is about
370 W m^-2^.

### `FLAG_LW_IN_T1_47_1_SOURCE`

: Provenance codes and their record counts over the 364,073 measured records. {#tbl-lwin-source}

| code | meaning | period | records | share |
|---|---|---|---|---|
| 0 | CNR4, its own calibration factor | from 2022-01-07 | 82,828 | 22.8 % |
| 1 | CNR1 at 12.83 µV/W/m^2^, the pyrgeometer's own factor | 2016-06-07 to 2021-12-14 | 96,037 | 26.4 % |
| 2 | CNR1 at 10.03 µV/W/m^2^, the pyranometer's factor; **reads low** | before 2016-06-07 | 184,104 | 50.6 % |
| 3 | changeover, era undetermined | 2021-12-15 to 2022-01-06 | 1,104 | 0.3 % |

Code `3` marks the three weeks between the installation of the CNR4 and the arrival of its
own constants in the logger program. During that time, the new instrument was read with the
factor of the old instrument. Neither the maintenance record nor the data can assign this
interval to either side.

## Coverage

The measurement begins on **2005-09-14 13:15**, when the pyrgeometer channel was wired to
the tower logger. There is no longwave record before that date, and no record is
reconstructed. **364,073 of the 368,976 records carry a value (98.7 %).**

There are 998 gaps. Of these, 977 are one hour or shorter, and eight are longer than a day.
The longest gap is 20.6 days, from 1 to 21 January 2016. It is the site-wide outage during
which the tower logger was replaced. `PA` has the same gap.

: Years in which measured coverage is below 95 %. Every other year of 2006-2025 is at least
95 % measured, and January to September 2026 is complete. {#tbl-lwin-coverage}

| year | measured | why |
|---|---|---|
| 2012 | 92.3 % | logger clock error, power-supply failure and storm damage |
| 2016 | 94.3 % | the January outage during which the logger was replaced |

In 2012, a logger clock error shifted one block of August by 15.5 hours. A failure of the
tower power supply in late July and August left records that were removed. Storm damage in late
October and November did the same. `LW_IN` shows no sign of either fault in its own values. It
also has no independent reference that could show a level error. The removal is therefore
based on the documented logger-wide fault, and it is the conservative choice.

## Known limitations {#known-limitations}

- **The record is not homogeneous across 7 June 2016.** Values before that date are about
  half the record. They read low by about 17 % of the difference between the value and
  $\sigma T_a^4$. This error is **not corrected**. A correction must split each stored value
  into the emission of the instrument and its net signal, and this split needs the body
  temperature of the radiometer. This product does not read that channel. Also, the available
  files cannot verify how the processing of the earlier values treated that channel. A rescale
  with air temperature as a proxy would put an unverified model into the exported numbers.
  Instead, the `SOURCE` flag marks the affected era.
- **The record also changes across December 2021, and the cause is not established.** The
  radiometer was replaced (CNR1 to CNR4) on 14 December 2021. The screening software changed
  from `mst` to `diive` at the turn of the year. The two changes cannot be separated, and
  there is no reference to test either of them. The clear-sky part of the signal changes by
  about 11 %, about half the size of the June 2016 change. After removal of the temperature
  difference between the two periods, this change explains most of the 6.5 W m^-2^ between
  them. Three causes agree equally well with the change:
  - a change of instrument;
  - a change of screening;
  - a gradual change in the lower atmosphere, which moved the same statistic in the same
    direction from 2019 to 2024 and reversed through 2025 and the dry year 2026.

  Nothing is corrected. Allow for a change of this order across that date. The `SOURCE`
  flag separates the two instruments.
- **The January 2016 acquisition change did *not* move this series.** That change moved
  `TA_T1_47_1` by 1.3 °C. It is easy to confuse with the June date five months later. The
  logger program installed at the changeover applies the same conversion as the programs
  before it. The four months between the two 2016 dates behave like an ordinary year.
- **The series contains gaps and is not gap-filled.** Code that assumes a complete series
  will fail or propagate `NaN`.
- **There is no independent reference for this variable at the site.** MeteoSwiss Lägern
  has no longwave channel, and NABEL has no pyrgeometer. The below-canopy sensor installed in
  2024 measures a different quantity. Every statement on this page is based on the physical
  relation between longwave radiation and air temperature, not on a second instrument. The
  evidence is therefore weaker than for `SW_IN` or `TA`. Where the evidence does not identify
  a cause, notebook `06` says so.
- **Summer 2026 was unusually dry and clear.** At MeteoSwiss Lägern, relative humidity was
  95 % or higher in 0.7 to 5.5 % of the half-hours of July to September 2026. In the same
  months of 2019-2025, it was 4 to 38 %. With so few overcast nights, the overcast ceiling of
  nighttime apparent emissivity (its 95th percentile) falls to 0.93 to 0.95 in those months.
  This is below the same months of every earlier year. This ceiling is one of the two checks
  in notebook `06`. It falls in the same way when it is calculated with the Lägern air
  temperature, so the drop comes from the weather, not from the sensor.
- **Absolute accuracy is limited by the applied calibration.** Both CNR1 eras convert the
  pyrgeometer with a single factory constant and no correction for the dome. The two
  radiometer channels of the successor instrument differ by 28 % in sensitivity, the scale
  of the error removed in June 2016. The remaining error is the ordinary field uncertainty of
  an unventilated pyrgeometer. This uncertainty is larger than for the shortwave channel of
  the same instrument.
