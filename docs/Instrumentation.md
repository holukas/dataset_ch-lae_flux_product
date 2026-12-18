# Instrumentation

This page lists the instruments that produced the measurements in this dataset,
and the period in which each instrument was in place. Three sources give the
sensor identities. In order of authority, they are:

- the **datalogger programs**, which name the channel, its sensor and its
  conversion constants. They are the only source for how a raw signal became a
  value.
- the **GIN fieldbook** device columns (`Device Name`, `Device Model`), which name
  the physical unit and its serial number at a location.
- [Yearly Notes](Yearly_Notes.md), whose `Setup EC` table is the authority for the
  eddy covariance setup periods, sensor separations and flux-run configuration.

::: {.callout-warning title="Fieldbook dates are entry dates, not deployment dates"}

The GIN export records when an entry was written, not when a device was
installed. Entries dated **1 January 2016** (and 2003, 2006) are backdated
inventory imports from the introduction of GIN. If the earliest entry of a
device carries one of these dates, the device was already at the site. Its
installation date is not in the export. Only entries that describe an event (a
replacement, a repair, a device marked defective) give a valid date.

:::

## Eddy covariance system, 47 m

Two gas analysers operated at this level. The fluxes are processed for each
analyser, not for each year.

- The fluxes in FP2026.1 come from the LI-7200 (`IRGA72`) only.
- The LI-7500 (`IRGA75`) fluxes are under investigation and not released. The merged
  record of the [current processing](Current_Processing.md) takes the fluxes of 2004 to 2015
  from the LI-7500 and the fluxes from 1 January 2016 from the LI-7200. The column `FLAG_FLUX_SOURCE` gives the
  analyser of each half-hour (`75` or `72`).
- The merged record does not use the LI-7500 fluxes of the parallel years and of
  the 2019 stand-in period.

[Comparisons of the LI-7500 years](IRGA75_Comparisons.md) summarises the checks of
the LI-7500 measurement in the early years.

| instrument | role | period |
|---|---|---|
| Gill sonic anemometer | wind components, sonic temperature | 2004-present, orientation 209° (a possible change to 206° from `2005_2` is not resolved, see [Yearly Notes](Yearly_Notes.md)); an HS-100 (serial 000027) until 19 December 2019 and an HS-50 (serial 000063) after that date, according to the GIN fieldbook, which has no sonic record before 2016 |
| LI-COR LI-7500 (open path, `IRGA75`) | CO~2~ and H~2~O densities | 30 March 2004 until removal on 12 December 2017; again from 17 January to 20 March 2019 (setup period `2019_3`), as a stand-in for the defective LI-7200 |
| LI-COR LI-7200 (enclosed path, `IRGA72`) | CO~2~ and H~2~O mole fractions | from 11 January 2016 |

The two analysers ran in parallel from 11 January 2016 to 12 December 2017. The
LI-7500 was removed from the site on 12 December 2017. It continued to write
empty values into the data stream until its removal from the stream on
31 January 2018. The setup table therefore lists it for two more periods with no
flux run.

Changes to the LI-7200 (`IRGA72`):

- `IRGA72` covers two physical LI-7200 units, which were exchanged inside the 2019
  gap. The second unit has a different column set in the raw stream.
- The analyser was moved on the boom in March 2023. This move changed its
  separation from the sonic.
- The fieldbook records the installation of a freshly calibrated LI-7200 on
  2 December 2025.

The setup table of the [Yearly Notes](Yearly_Notes.md) gives the dates for each
setup period. The overview notebook
[FLUX_NEE](notebooks/90_OVERVIEW/FLUX_NEE.html) divides the merged `NEE` record into
seven phases by these changes of analyser, unit and mounting.

The fieldbook records the enclosed-path system at this level as an **LI-7200RS
head** with an **LI-7550 analyser unit** and an **LI-7200-101 flow module**.

## Meteorological sensors, 47 m

These sensors produce the tower series that
[Meteorological data](Meteo_Data.md) documents.

| variable | instrument | period | source |
|---|---|---|---|
| `TA`, `RH` | Rotronic MP101A, read as a single-ended analog voltage (multiplier 0.1, offset 0) | until 21 January 2016 | CR10X logger program |
| `TA`, `RH` | Campbell Scientific CS215, on SDI-12 (multiplier 1) | 21 January 2016 to 5 June 2026 | CR1000 logger program |
| `TA`, `RH` | Campbell Scientific HygroVUE10, on SDI-12, on the channel of the CS215 | from 5 June 2026 | fieldbook |
| `SW_IN`, `SW_OUT`, `LW_IN`, `LW_OUT` | Kipp & Zonen CNR1, SN 020484, sensitivity 10.03 µV W^-1^ m^2^ (multiplier 99.7009, offset 0) applied to **all four** channels | 14 September 2005 until December 2021 | CR10X and CR1000 logger programs |
| `SW_IN`, `SW_OUT`, `LW_IN`, `LW_OUT` | Kipp & Zonen CNR4, SN 212965, sensitivities 13.89 (SW in), 14.38 (SW out), 10.85 (LW in), 11.33 (LW out) µV W^-1^ m^2^, **one per channel** | installed 14 December 2021 | fieldbook |
| `PPFD_IN` | Kipp & Zonen PAR LITE, SN 050590, sensitivity 5.65 µV µmol^-1^ m^2^ s (primary, incoming) | installed 8 January 2016 | fieldbook |
| `PPFD_OUT` | Kipp & Zonen PAR LITE, SN 050603, sensitivity 5.26 µV µmol^-1^ m^2^ s (secondary, outgoing) | installed 8 January 2016 | fieldbook |
| PAR, total and diffuse | Delta-T BF2 sunshine sensor, SN BF2116 | entries 2016-2024, active | fieldbook |
| PAR | Kipp & Zonen PQS-1, SN 110145 | at this level from July 2011, inactive in every later entry | fieldbook |
| wind speed | Vector Instruments A100LK cup anemometer, SN 16697, which replaced a broken A100L | installed 8 January 2016 | fieldbook |
| - | Campbell Scientific CR1000 datalogger | from January 2016 (CR10X before) | fieldbook, logger programs |

The date **8 January 2016** appears in several rows because all this work was one
visit. The boom was retracted that morning. Then the following were installed
together: the LI-7200 with its analyser and flow-module box, the replacement cup
anemometer, both Kipp & Zonen PAR sensors and a new tower box. The first raw
binary of the LI-7200 is three days later, on 11 January 2016. A new
reflected-PAR sensor was also fitted once before, at the end of June or start of
July 2008. That entry is a remark added later, and it dates the work only to
within about two weeks.

**The temperature and humidity sensor is identified from the logger programs
alone.** The fieldbook records **no** temperature or humidity device at the 47 m
level before June 2026. The first such entry is a Campbell HygroVUE10, added on
5 June 2026, which replaced the CS215 on the same channel (see
[Air temperature](Meteo_Data_TA.md) and [Relative humidity](Meteo_Data_RH.md)). The
MP101A and CS215 identifications and the January 2016 date of the change rest on
the CR10X and CR1000 programs and on the step in the data. The
[Air temperature](Meteo_Data_TA.md) page quantifies and corrects the step.

**The fieldbook gives the date of the radiometer change. The logger programs give
the calibration.** The CNR1 is older than GIN and has no device entry of its own.
A 2008 entry records a relay replacement for the CNR1 on the CR10X meteo logger of
the tower. This entry confirms that the CNR1 was in service then. The CNR4 was
installed on 14 December 2021. Neither instrument change moved the shortwave
series measurably. The product notebook tests this (see
[Incoming shortwave radiation](Meteo_Data_SW_IN.md)).

**One constant for four detectors.** A CNR1 head holds four sensors, and the
factory calibrates each sensor separately. The logger programs convert all four
with a single factor, that of the pyranometer. The longwave and outgoing channels
were thus converted with a factor that is not their own. The CNR4 is converted
with four separate sensitivities. A channel-by-channel comparison of the two
instruments must therefore allow for that difference. Both outgoing products flag
the instrument era for this reason.

**Two dates are easy to confuse.** The CNR1 instruction first appears in the
logger program of **18 August 2005**, which measures all four channels. The
program of **14 September 2005** changed the relay and moved the outgoing channels
onto different differential inputs. The record of the archive starts on the same
day. The period column of the table gives the start of the record, not the date of
the program.

**The serial is not fully reconciled.** The logger program comments and this table
give the tower CNR1 as **SN 020484**. The fieldbook row for the exchange on
14 December 2021 names **CNR1_020522**, at a different location. This difference
is most likely a bookkeeping artefact in GIN and not a second instrument, but it
is not resolved.

::: {.callout-warning title="Unverified: 14 December 2021 to 7 January 2022"}

The CNR4 was installed on **14 December 2021**. The installation entry notes that
the logger script still needed changes for the new calibration constants. The
logger program was updated on **7 January 2022**. The update added the four CNR4
sensitivities and new raw-voltage variables.

The conversion that the logger applied in the 24 days between the two dates is
not recorded. If the logger read the CNR4 with the multiplier of the CNR1, the
values of that period are wrong by the ratio of the two sensitivities.

Two products tested the window. Together they bound the error, but they do not
identify the constant.

- [Outgoing shortwave radiation](Meteo_Data_SW_OUT.md) compares the window with
  the MeteoSwiss Lägern station. The levels are **not** consistent with the old
  constant still in use. This result argues against the worst case.
- [Outgoing longwave radiation](Meteo_Data_LW_OUT.md) bounds any error there at
  about 1.6 W m⁻², approximately 0.5 % of the reported value. A conversion error
  scales only the small net signal that a pyrgeometer measures. It does not scale
  the large Stefan-Boltzmann term added to that signal.

All four radiation products flag the window but do not correct it. If a
correction is derived, it must apply to all four channels together, because they
share the head and the constant. The bound limits the error. It does not show
that there is no error.

:::

## Soil profile, forest floor (FF1)

The soil sensors were replaced as a set on **19 March 2020**. This is the main
date for the soil variables. It is a change of sensor generation with no overlap,
so a calibration cannot remove the step across it.

| variable | instrument | depths | period |
|---|---|---|---|
| soil water content | Decagon ECH2O **EC-20** | 0.05, 0.1, 0.2, 0.3 m | until 19 March 2020 |
| soil water content | METER **TEROS 12** | 0.05, 0.1, 0.2, 0.3, 0.5 m | from 19 March 2020 |
| water potential | Decagon **MPS-2** | 0.05, 0.1, 0.6 m | until 19 March 2020 for the shallow depths |
| water potential | METER **TEROS 21** | 0.2, 0.3, 0.5 m | from 19 March 2020 |
| soil temperature | Campbell **107** thermistor | 0.05 m | until March 2021 |
| soil temperature | Campbell **109** thermistor | 0.05 m | from 24 March 2021 |
| soil heat flux | **three** Hukseflux **HFP01** plates | 0.05 m | three until 24 March 2021, two after |

The soil heat flux row describes three sensors. The GIN device records list three
HFP01 plates at this location. One plate was discarded at the rebuild of the
logger box on 24 March 2021, and the other two were kept. The product therefore
exports three plate columns, and the third column ends in 2021. The plates are
metres apart under a deciduous canopy, so they are not replicates. Under leaf-off
sunflecks, one plate can read several times the value of another, because the
light reaches them differently.

The plate depth is the depth declared in the archive, not a surveyed value. The
field names carry 0.05 m until the end of 2011, 0.025 m from 2012 to March 2021,
and 0.05 m again after that. The product notebook uses the size and timing of the
daily cycle to test whether the plates were reburied shallower. The result
matches neither a move nor an unchanged depth, so the question is open. See
[Soil heat flux](Meteo_Data_G.md).

The 0.5 m depth exists only in the TEROS 12 generation. The soil-water-content
product therefore carries a homogenised second column at four depths, and on
purpose no such column at 0.5 m. A second profile, **FF2**, carries MPS-2 water
potential sensors at 0.05, 0.1, 0.15, 0.2 and 0.3 m.
[Soil water content](Meteo_Data_SWC.md) and
[Soil temperature](Meteo_Data_TS.md) document the coverage, the flags and the
step between the sensor generations.

The subcanopy station (`M1_2`) carries:

- a **CS215** temperature and humidity sensor, installed on 26 March 2021 to
  replace a Rotronic MP100;
- an Apogee SQ-521 and a LI-COR LI-190SA quantum sensor;
- an Apogee SN-500-SS net radiometer;
- a W200P wind vane.

The forest-floor data acquisition uses a CR1000 with an AM16/32B multiplexer until
March 2021, and an ARK-1124C from October 2021.

## Profile masts

The site has a temperature, humidity and wind profile on the tower and on
satellite masts (`T1_17.5`, `T1_35`, `M2`, `M3`, `M4`). Its temperature and
humidity sensors are Rotronic units of several generations: MP101, MP400H and
MP402H transmitters with HygroClip S2, S3 and HC2-S3 probes. Individual heads were
replaced more than once between 2015 and 2021. Its wind sensors are Gill
WindSonics. **None of these profile sensors contributes to this dataset**, which
takes its meteorology from the 47 m level and the forest floor. This page lists
them only because published descriptions of the site sometimes name them.

## Published descriptions that disagree

Three sensor identities in @shekhar_contrasting_2024 do not agree with the
fieldbook or the logger programs. The table lists them for readers who compare
this dataset with that study.

| quantity | @shekhar_contrasting_2024 | fieldbook and logger programs |
|---|---|---|
| temperature and humidity | **Rotronic HygroClip HC2-S3** | The fieldbook holds HygroClip HC2-S3 units at CH-LAE, but on the profile masts (`M3`, `M4`, `T1_35`), never at the 47 m level that supplies this dataset. The logger programs give the MP101A and CS215 listed above. |
| soil moisture | **Decagon ECH2O EC-5** | The string `EC-5` does not occur anywhere in the fieldbook export. The CH-LAE profile is EC-20 and then TEROS 12. The study assigns EC-20 to the subalpine site that it compares with CH-LAE, so the study appears to transpose the sensors of the two sites. |
| radiation | **Delta-T BF2**, serial `BF2116`, assigned to the subalpine site | The serial is registered in the fieldbook at CH-LAE, at the 47 m level. |

These differences affect only the attribution of the instruments, not the values
in either dataset.

## References

::: {#refs}
:::
