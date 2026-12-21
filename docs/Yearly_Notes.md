# Yearly Notes

This page lists the eddy covariance setup periods and, for each year, the flux versions, the
software used and notes on specific periods.

- FP2026.1 (2016 to September 2026) takes its fluxes from a Level-1 re-run of the whole `IRGA72`
  record in September and October 2026. The re-run has one EddyPro run for each setup period.
  [Dataset versions](Dataset_Versions.md) gives the release details.
- The [current processing](Current_Processing.md) (not released) takes its `IRGA75` fluxes from a
  Level-1 re-run of the whole `IRGA75` record in October 2026. This re-run also has one EddyPro run
  for each setup period. Its merged record uses these fluxes for 2004 to 2015.
  [Level-1: EddyPro settings](L1_EddyPro_Settings.md) lists the runs.
- The year sections list the earlier flux versions and notes on specific periods. The notes cover
  each instrument problem and each period removed by hand, with the evidence and the exact ranges.
  [Level-3.2](L3.2.md#instrument-problems-and-periods-removed-by-hand) lists them in one table.
- The [setup table on the Swiss FluxNet site page](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/)
  defines the numbered notes of the setup table, `(1)` to `(24)`. The notes describe corrections,
  unusable periods and time-lag settings. Read each setup period together with its notes.
- The [Swiss FluxNet Flux Processing Chain](https://www.swissfluxnet.ethz.ch/index.php/data/ecosystem-fluxes/flux-processing-chain/)
  defines the flux levels.
- This page gives periods as raw eddy covariance file names, e.g. `2013070615.b02`. The name gives
  the start time of the file. A file usually holds 6 hours of 20 Hz data.

## Sonic anemometer

- **Model** (from the GIN fieldbook): a Gill HS-100 (serial 000027) until 19 December 2019, then a
  Gill HS-50 (serial 000063). The electronics unit of the HS-100 stayed in use until
  10 January 2020. The fieldbook has no sonic record before 2016, so it does not confirm the
  `HS50-B` in the earlier rows of the setup table. Where the fieldbook and the table do not agree,
  the fieldbook is correct.
- **Height and orientation**: 47 m and 209° in all years. The histograms of wind direction for
  2004 to 2019 are very similar from year to year. They give an orientation of 209° from north.
  One of the oldest setup files, `locations.table`, gives orientations between 183° and 209°. This
  page does not use it. Note 5 records a possible change to 206° from `2005_2`. This change is not
  resolved.

::: {.callout-tip title="Notebooks: wind direction checks"}

- [14_IRGA75-L0_check_winddir](notebooks/00_L0_CHECKS/IRGA75/14_IRGA75-L0_check_winddir.html)
- [04_IRGA72-L0_check_winddir_2016-2026.09](notebooks/00_L0_CHECKS/IRGA72/04_IRGA72-L0_check_winddir_2016-2026.09.html)

:::

## Abbreviations

- `EC`: eddy covariance
- `FF-`: final fluxes
- `IRGA`: infrared gas analyser, used for the fluxes of CO~2~ and H~2~O (`LE`, latent heat;
  `ET`, evapotranspiration)
- `SA`: sonic anemometer, used for the sensible heat flux `H`
- `IRGA75`: open-path LI-7500; `IRGA72`: enclosed-path LI-7200

## Earlier datasets

- `Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209`: [ICOS/FLUXNET Warm Winter 2020 ecosystem eddy covariance flux product](https://doi.org/10.18160/2G60-ZHAK)
- `Level-3-4_FLUXNET2015-FN-20190606-beta-3`: [FLUXNET Drought-2018 ecosystem eddy covariance flux product](https://doi.org/10.18160/YVR0-4898)
- `Level-3-4_FLUXNET2015-FN-20161021`: [FLUXNET2015 Dataset](https://fluxnet.org/data/fluxnet2015-dataset/), described in [Pastorello et al. (2020)](https://doi.org/10.1038/s41597-020-0534-3)
- `Level-3-4_FLUXNET-CH4-2020_V1_2012-2016`: [FLUXNET-CH4 Community Product](https://fluxnet.org/data/fluxnet-ch4-community-product/)
- [CH-LAE FP2021 (2004-2020): PI dataset](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/)
- [CH-LAE FP2022 (2004-2022)](https://doi.org/10.3929/ethz-b-000582198)

## Setup EC

| Year   | Binaries From  | Binaries To    | BICO | SA     | GA1          | GA2          | FR      | SA ORI     | GA1 SEP                   | GA2 SEP                   | NOTES        |
| ------ | -------------- | -------------- | ---- | ------ | ------------ | ------------ | ------- | ---------- | ------------------------- | ------------------------- | ------------ |
| 2004_1 | 2004033014.b16 | 2004123123.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | N+33 E0 V-5               | \-                        |              |
| 2005_1 | 2004123123.b00 | 2005093010.b48 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | N+33 E0 V-5               | \-                        |              |
| 2005_2 | 2005093011.b57 | 2005101111.b00 | F    | HS50-B | IRGA75-A     | QCL-L2       | B / -   | 47m / 209° |                           |                           | (1)(2)       |
| 2005_3 | 2005101111.b38 | 2005111211.b00 | G    | HS50-B | IRGA75-A     | QCL-L        | C / -   | 47m / 209° |                           |                           | (1)(3)       |
| 2005_4 | 2005111215.b55 | 2005123023.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | N+33 E0 V-5               | \-                        |              |
| 2006_1 | 2006010308.b00 | 2006123123.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | N+33 E0 V-5               | \-                        |              |
| 2007_1 | 2006123123.b00 | 2007123123.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | N+33 E0 V-5               | \-                        |              |
| 2008_1 | 2007123123.b00 | 2008051611.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | \-                        |                           |              |
| 2008_2 | 2008051617.b52 | 2008061711.b00 | H    | HS50-B | IRGA75-A     | QCL-ISO      | D / -   | 47m / 209° |                           |                           | (4)(5)       |
| 2008_3 | 2008061716.b20 | 2008063011.b00 | H    | HS50-B | IRGA75-A     | (QCL-ISO)    | D / -   | 47m / 209° |                           |                           | (6)          |
| 2008_4 | 2008063012.b58 | 2008123123.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | \-                        |                           |              |
| 2009_1 | 2008123123.b00 | 2009123123.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | \-                        |                           |              |
| 2010_1 | 2009123123.b00 | 2010123123.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | \-                        |                           |              |
| 2011_1 | 2010123123.b00 | 2011123120.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | \-                        |                           |              |
| 2012_1 | 2011123120.b00 | 2012123120.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | \-                        |                           |              |
| 2013_1 | 2012123120.b00 | 2013123120.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | \-                        |                           | (8)          |
| 2014_1 | 2013123120.b00 | 2014123120.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | \-                        |                           |              |
| 2015_1 | 2014123120.b00 | 2015123119.b00 | A    | HS50-B | IRGA75-A     | \-           | A       | 47m / 209° | N+33 E0 V-5               | \-                        |              |
| 2016_1 | 2015123119.b00 | 2016011113.b00 | A    | HS100  | IRGA75-A     | \-           | A       | 47m / 209° | N+33 E0 V-5               | \-                        |              |
| 2016_2 | 2016011115.b05 | 2016052601.b00 | C    | HS100  | IRGA75-A     | IRGA72-B     | E1 / E2 | 47m / 209° | N+33 E0 V-5               | N+6 E-1 V-15 TL100 TD0.53 | (20)         |
| 2016_3 | 2016052607.b00 | 2016123119.b00 | C    | HS100  | IRGA75-A     | IRGA72-B     | E1 / E2 | 47m / 209° | N+33 E0 V-5               | N+6 E-1 V-15 TL100 TD0.53 | (21)         |
| 2017_1 | 2016123119.b00 | 2017121207.L00 | C    | HS100  | IRGA75-A     | IRGA72-B     | E1 / E2 | 47m / 209° | N+33 E0 V-5               | N+6 E-1 V-15 TL100 TD0.53 | (9)          |
| 2017_2 | 2017121417.L22 | 2017123119.L00 | D    | HS100  | (IRGA75-A)   | IRGA72-B-GN1 | \- / E2 | 47m / 209° | \-                        | N+6 E-1 V-15 TL100 TD0.53 | (10)(15)     |
| 2018_1 | 2017123119.L00 | 2018013107.L00 | D    | HS100  | (IRGA75-A)   | IRGA72-B-GN1 | \- / E2 | 47m / 209° | \-                        | N+6 E-1 V-15 TL100 TD0.53 | (10)(15)     |
| 2018_2 | 2018013111.L28 | 2018051819.L00 | E    | HS100  | IRGA72-B-GN1 | \-           | F       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (11)(15)(19) |
| 2018_3 | 2018051901.L00 | 2018060707.L00 | E    | HS100  | IRGA72-B-GN1 | \-           | F       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (15)(19)     |
| 2018_4 | 2018060713.L00 | 2018123119.L00 | E    | HS100  | IRGA72-B-GN1 | \-           | F       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (15)         |
| 2019_1 | 2018123119.L00 | 2019011013.L00 | E    | HS100  | IRGA72-B-GN1 | \-           | F       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (15)         |
| 2019_2 | 2019011015.L54 | 2019011707.L00 | E    | HS100  | IRGA72-B-GN1 | \-           | F2      | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (15)(13)(17) |
| 2019_3 | 2019011713.L22 | 2019032007.L00 | A    | HS100  | IRGA75-A     | \-           | A       | 47m / 209° | N+33 E0 V-5               | \-                        | (16)(24)     |
| 2019_4 | 2019032019.L00 | 2019123119.L00 | B    | HS100, HS50 | IRGA72-A     | \-           | G       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (14)(18)     |
| 2020_1 | 2019123119.L00 | 2020123119.L00 | B    | HS50   | IRGA72-A     | \-           | G       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        |              |
| 2021_1 | 2020123119.L00 | 2021121313.L00 | B    | HS50   | IRGA72-A     | \-           | G       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        |              |
| 2021_2 | 2021121415.L51 | 2021123119.L00 | ?    | HS50   | IRGA72-A     | \-           | G       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (22)         |
| 2022_1 | 2021123119.L00 | 2022020215.L26 | ?    | HS50   | IRGA72-A     | \-           | G       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (22)         |
| 2022_2 | 2022020710.L59 | 2022030910.L26 | B    | HS50   | IRGA72-A     | \-           | G4      | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (12)         |
| 2022_3 | 2022030911.L07 | 2022111719.L00 | B    | HS50   | IRGA72-A     | \-           | G       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (7)          |
| 2022_4 | 2022111801.L00 | 2022123119.L00 | B    | HS50   | IRGA72-A     | \-           | G3      | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        | (7)          |
| 2023_1 | 2022123113.L00 | 2023031313.L00 | B    | HS50   | IRGA72-A     | \-           | G       | 47m / 209° | N+6 E-1 V-15 TL100 TD0.53 | \-                        |              |
| 2023_2 | 2023031319.L00 | 2023123119.L00 | B    | HS50   | IRGA72-A     | \-           | G2      | 47m / 209° | N+11 E+1 V-1 TL100 TD0.53 | \-                        | (23)         |
| 2024_1 | 2023123119.L00 | 2024123119.L00 | B    | HS50   | IRGA72-A     | \-           | G2      | 47m / 209° | N+11 E+1 V-1 TL100 TD0.53 | \-                        |              |
| 2025_1 | 2024123119.L00 | 2025123119.L00 | tbc  | HS50   | IRGA72-A     | \-           | G2      | 47m / 209° | N+11 E+1 V-1 TL100 TD0.53 | \-                        | (a)          |
| 2026_1 | 2025123119.L00 | 2026093019.L00 | tbc  | HS50   | IRGA72-A tbc | \-           | tbc     | 47m / 209° | N+11 E+1 V-1 TL100 TD0.53 | \-                        | (a)          |

: EC setup periods. `tbc`: to be checked. {#tbl-setup-ec}

Notes on the table:

- For `2025_1` and `2026_1`, the raw-file ranges come from the Level-1 EddyPro output. So do the
  sonic model, height, orientation and analyser separation. The sources are the names of the first
  and last raw files processed, and the instrument metadata of each run. The processing of
  `2026_1` stops at the raw file that starts on 30 September 2026 at 19:00. The `BICO` and `FR`
  configuration letters have no published legend. They are still to be checked for these two
  periods.
- The end of `2022_4` was previously given as `2023123119.L00`. The Level-1 run of `2022_4` ends
  with the raw file that starts on 31 December 2022 at 19:00. The table now gives
  `2022123119.L00`.
- **(a)** The fieldbook records the installation of a freshly calibrated LI-7200RS head (72H0577)
  with analyser unit AIU2485 at 47 m on **2 December 2025**. This date is within `2025_1`. It is
  still to be checked whether this date is a setup boundary. The Level-1 run of `2025_1` covers
  the whole year as one run.

***
## 2026

### Raised scatter in January 2026 {#raised-scatter-in-january-2026}

- From 15 January to 4 February 2026, the nighttime scatter of `FC` from the LI-7200 (`IRGA72`)
  was about twice its seasonal level. The scatter stayed at this level after the outlier tests.
  Winter daytime values were more than 20 µmol m-2 s-1.
- The signal strength fell from 93 to 87. The scatter stopped after the cleaning of the LI-7200 on
  4 February.
- `FC` and `LE` of 15 January to 4 February are removed by hand at Level 3.2.

***
## 2025

### Level-1 fluxes for FLUXNET

These fields come partly from an unedited template and are still to be checked. The instruments
and the setup link are corrected. FP2026.1 takes the fluxes of this year from the 2026 Level-1
re-run.

- **Setup**: [EC raw binary format for CH-LAE](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/)
- **Instruments**: HS50, IRGA72
- **Scripts**: [bico](https://github.com/holukas/bico) v1.6.5, [fluxrun](https://github.com/holukas/fluxrun) v1.4.1 ([EddyPro](https://www.licor.com/env/products/eddy-covariance/eddypro) v7.0.9)
- **FLUXNET upload**: 20 Apr 2025
- **Notes**: calculated without angle-of-attack correction

***
## 2024

### Level-1 fluxes for FLUXNET

These fields come partly from an unedited template and are still to be checked. The instruments
and the setup link are corrected. FP2026.1 takes the fluxes of this year from the 2026 Level-1
re-run.

- **Setup**: [EC raw binary format for CH-LAE](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/)
- **Instruments**: HS50, IRGA72
- **Scripts**: [bico](https://github.com/holukas/bico) v1.6.5, [fluxrun](https://github.com/holukas/fluxrun) v1.4.1 ([EddyPro](https://www.licor.com/env/products/eddy-covariance/eddypro) v7.0.9)
- **FLUXNET upload**: 20 Apr 2025
- **Notes**: calculated without angle-of-attack correction

***
## 2023

### Level-1 fluxes for FLUXNET

These fields come partly from an unedited template and are still to be checked. The instruments
and the setup link are corrected. FP2026.1 takes the fluxes of this year from the 2026 Level-1
re-run.

- **Setup**: [EC raw binary format for CH-LAE](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/)
- **Instruments**: HS50, IRGA72
- **Scripts**: [bico](https://github.com/holukas/bico) v1.6.5, [fluxrun](https://github.com/holukas/fluxrun) v1.4.1 ([EddyPro](https://www.licor.com/env/products/eddy-covariance/eddypro) v7.0.9)
- **FLUXNET upload**: 20 Apr 2025
- **Notes**: calculated without angle-of-attack correction

### Zero sample flow of the LI-7200 in August 2023 {#zero-sample-flow-of-the-li-7200-in-august-2023}

- From 11 August 10:45 to 14 August 13:15, 2023 (`TIMESTAMP_MIDDLE`), the logged sample flow of the
  LI-7200 (`IRGA72`) was zero. Before and after this period, it was about 14. The flow stopped on
  the day of a site visit. The fieldbook has no entry on the LI-7200. The signal strength changed
  from 93 to 100 at the same time.
- `FC` lost most of its daytime uptake. Its mean from 10:00 to 14:00 was −2 to −4 µmol m-2 s-1.
  On the four days before and the three days after, it was −13 to −25. In the same hours, `LE` was
  3 to 87 W m-2, against 236 to 431. `H`, from the sonic anemometer alone, and the incoming
  shortwave radiation stayed normal. Unlike in [May 2021](#low-sample-flow-of-the-li-7200-in-may-2021),
  the CO2 mixing ratio in the cell stayed normal.
- `FC` and `LE` of this period are removed by hand at Level 3.2. `H` is kept.

![CH-LAE 2023: zero sample flow of the LI-7200 from 11 to 14 August 2023. From top: CO2 flux, LE and H, incoming shortwave radiation, flow rate, CO2 mixing ratio in the cell. Shaded: the period removed by hand](images/CH-LAE_2023_IRGA72_low_flow_Aug2023.png)

### Deprecated versions

- **FF-202407**: Final Flux Version HS50_IRGA72_FF-202407

***
## 2022

### Low sample flow of the LI-7200 in December 2022 {#low-sample-flow-of-the-li-7200-in-december-2022}

- From 5 to 20 December 2022, the logged sample flow of the LI-7200 (`IRGA72`) was low and
  intermittent. From 8 to 19 December, it was mostly 0 to 3. At this flow, ambient air no longer
  flushes the measuring cell.
- After all quality tests, the nighttime `NEE` that is kept is +5 to +16 µmol m-2 s-1 at about
  -8 °C. These values are far above a plausible winter respiration.
- `FC` and `LE` are removed by hand at Level 3.2 from 2022-12-05 17:15 to 2022-12-20 11:15
  (`TIMESTAMP_MIDDLE`, both ends included). `H` is kept. FP2026.1 still contains these values
  ([Issues](Issues.md#faulty-sample-flow-of-the-li-7200-in-december-2022)).
- From March to November 2022, the flow channel reads 0.0 while the fluxes are normal. This is a
  logging fault of the channel. The logged flow of this period cannot be used to find flow faults.

### Level-1 fluxes for FLUXNET

These fields come partly from an unedited template and are still to be checked. The instruments
and the setup link are corrected. FP2026.1 takes the fluxes of this year from the 2026 Level-1
re-run.

- **Setup**: [EC raw binary format for CH-LAE](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/)
- **Instruments**: HS50, IRGA72
- **Scripts**: [bico](https://github.com/holukas/bico) v1.6.5, [fluxrun](https://github.com/holukas/fluxrun) v1.4.1 ([EddyPro](https://www.licor.com/env/products/eddy-covariance/eddypro) v7.0.9)
- **FLUXNET upload**: 20 Apr 2025
- **Notes**: calculated without angle-of-attack correction

### Deprecated versions

- **FF-202306**: Final Flux Version HS50_IRGA72_FF-202306

***
## 2021

### Level-1 fluxes for FLUXNET

These fields come partly from an unedited template and are still to be checked. The instruments
and the setup link are corrected. FP2026.1 takes the fluxes of this year from the 2026 Level-1
re-run.

- **Setup**: [EC raw binary format for CH-LAE](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/)
- **Instruments**: HS50, IRGA72
- **Scripts**: [bico](https://github.com/holukas/bico) v1.6.5, [fluxrun](https://github.com/holukas/fluxrun) v1.4.1 ([EddyPro](https://www.licor.com/env/products/eddy-covariance/eddypro) v7.0.9)
- **FLUXNET upload**: 20 Apr 2025
- **Notes**: calculated without angle-of-attack correction

### Low sample flow of the LI-7200 in May 2021 {#low-sample-flow-of-the-li-7200-in-may-2021}

- From 28 April to 27 May 2021, the sample flow of the LI-7200 (`IRGA72`) fell from its usual 11
  to 14 to below 1 (logged flow rate). It was normal again for one day, from 20 May 11:15 to
  21 May 21:15.
- At this flow, ambient air no longer flushes the measuring cell. The CO2 mixing ratio in the cell
  rose to more than 800 µmol mol-1. `FC` and `LE` lost their diurnal cycle and stayed near zero.
  `H`, from the sonic anemometer alone, and the incoming shortwave radiation stayed normal. The
  values passed the automatic tests because a flux near zero lies within every limit.
- `FC` and `LE` of the two low-flow periods are removed by hand at Level 3.2: 2021-04-28 20:15 to
  2021-05-20 11:15 and 2021-05-21 21:45 to 2021-05-27 11:45 (`TIMESTAMP_MIDDLE`). The day of
  normal flow between them is kept, and so is `H`.

![CH-LAE 2021: low sample flow of the LI-7200 from 28 April to 27 May 2021. From top: CO2 flux, LE and H, incoming shortwave radiation, flow rate, CO2 mixing ratio in the cell. Shaded: the periods removed by hand](images/CH-LAE_2021_IRGA72_low_flow_May2021.png)

***
## 2020

### Gas analyser fault in November 2020 {#gas-analyser-fault-in-november-2020}

- From 8 November to 6 December 2020, the scatter of `FC` from the LI-7200 (`IRGA72`) rose to many
  times its usual level. The half-hourly values were from −190 to +190 µmol m-2 s-1. The flow rate
  and the sonic anemometer stayed normal. `LE` was more than the incoming radiation, and it
  scattered at night.
- The signal strength fell from 100 to about 60 on 12 November. It recovered after the replacement
  of the LI-7200 on 10 December.
- `FC` and `LE` of 8 to 27 November and 4 to 6 December are removed by hand at Level 3.2. The days
  between them are within the usual scatter. `H` is kept.

### Deprecated versions

| Version | `HS50-IRGA72_FF-202101` | `FF-202008` | `FF-202006` |
| --- | --- | --- | --- |
| Level-1 ID | Level-1_FR-20210419-120722 | Level-1_ID2020-08-12T001439 | Level-1_ID2020-06-15T110137 |
| Level-1.1 ID |  |  | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 | Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period |  | 2020, up to and including 30 Jun 2020 | 2020, up to and including 31 May 2020 |
| Instruments | HS50, IRGA72 | HS50, IRGA72 | HS50, IRGA72 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 7.0.6 (Level-1), [BICO](https://gitlab.ethz.ch/holukas/bico) v0.5.0, [FLUXRUN](https://gitlab.ethz.ch/holukas/fluxrun) v0.5.0, [diive](https://github.com/holukas/diive) v0.17.0, [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT 0.9.6](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool/-/releases/v0.9.6), [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 7.0.6, [diive](https://github.com/holukas/diive) v0.16.0 | [FCT 0.9.6](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool/-/releases/v0.9.6) with [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) v7.0.6 (Level-1), [FQC 2.1.2](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control/-/releases/v2.1.2) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1) | 13 Aug 2020 (Level-1) | not uploaded (originally meant for the ICOS Winter 2020 Initiative) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. Flux levels: [Flux Processing Chain](https://www.swissfluxnet.ethz.ch/index.php/data/ecosystem-fluxes/flux-processing-chain/). | Recalculated to include all fluxes up to 30 Jun 2020, as needed for the ICOS Winter 2020 Initiative. More information: [CH-MULTI / FF-202008](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-multi-ff-202008/). | Level-1 fluxes up to and including 31 May 2020. Screened meteo data were available only up to and including 27 May 2020 13:30, so the Level-2 fluxes end at that date. The fluxes were intended for the ICOS Winter 2020 dataset but were not used. FF-202008, with a longer period, was uploaded instead. More information: CH-LAE / FF-202006. |

***
## 2019

![The research site CH-LAE in Dec 2019. Photo: Markus Staudinger, Grassland Sciences Group, ETH Zurich](images/CH-LAE_2019_tower_byMarkusStaudinger_1620x1080.jpg)

### Sonic electronics, December 2019 to January 2020 {#sonic-electronics-december-2019-to-january-2020}

- The HS-50 replaced the HS-100 on 19 December 2019 (see [Instrumentation](Instrumentation.md)).
  But the electronics unit of the HS-100 stayed in use until 10 January 2020. For this reason, the
  fieldbook rates these data as possibly not entirely accurate.
- `H` of this period does not differ from the weeks around it and is kept.

### Deprecated versions

| Version | `HS50-IRGA72-IRGA75_FF-202101` | `HS50-IRGA75-IRGA72_FF-202006` |
| --- | --- | --- |
| Level-1 ID | Level-1_DIIVE-20210607-093449 (merged results from Level-1 IRGA72 fluxes and Level-1.1 IRGA75 fluxes) | Level-1_ID2020-06-27T001433 |
| Level-1.1 ID | only IRGA75: [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2019 (complete year) | 2019 (complete year) |
| Instruments | HS50, IRGA72, IRGA75 | HS50, IRGA75, IRGA72 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 7.0.6 (Level-1), [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.9.6, [diive](https://github.com/holukas/diive) v0.19.0-alpha, [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT 0.9.6](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool/-/releases/v0.9.6) with EP 7.0.6 (Level-1), [FIME 1.0.0](https://gitlab.ethz.ch/holukas/fime-file-merger/-/releases/v1.0.0) (merging Level-1), [FQC 2.1.1](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control/-/releases/v2.1.1) (Level-2), Amp v0.16.0 |
| FLUXNET upload | 09 Jun 2021 (merged Level-1 IRGA72 and Level-1.1 IRGA75 fluxes for the full FLUXNET Warm Winter 2020 dataset) | 13 Aug 2020 (Level-1) |
| Notes | For the period 2019_3, IRGA75 fluxes corrected for self-heating were used. They come from FF-202006 / Level-1_ID2020-06-27T001433 (next column). For this release, the IRGA75 fluxes of that run were corrected for self-heating. Updated during the creation of the PI dataset. Flux levels: [Flux Processing Chain](https://www.swissfluxnet.ethz.ch/index.php/data/ecosystem-fluxes/flux-processing-chain/). | Corrected for the [Wrong Calibration Gas 2017](https://www.swissfluxnet.ethz.ch/index.php/documentation/wrong-calibration-gas-2017/) issue. Affected periods: [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/). |

***
## 2018

### Flow module failure in May and June 2018 {#flow-module-failure-in-may-and-june-2018}

- The flow module of the LI-7200 (`IRGA72`) was defective from 19 May to 7 June 2018. This period
  was processed with the sonic anemometer only, so it has `H` but no `FC` and no `LE`.
- Before the failure, the sample flow fell:
  - On 17 May, it fell from about 13.6 to zero between 07:15 and 16:45. It then recovered for one
    night. From 18 May 07:45, it stayed at zero.
  - `FC` and `LE` were still recorded in these hours and are erratic. They are removed by hand at
    Level 3.2: 2018-05-17 07:15 to 16:45 and 2018-05-18 07:45 to 2018-05-19 11:45
    (`TIMESTAMP_MIDDLE`). The night of 17 to 18 May is kept.
- The low `LE` of 13 to 16 May is not a fault. The flow was normal, and these were cool, overcast
  days with little radiation.

### Failing LI-7200, December 2018 to January 2019 {#failing-li-7200-december-2018-to-january-2019}

- From December 2018, the LI-7200 (IRGA72-B) had these faults: low signal strength, an iced inlet
  filter, error codes and repeated stops of the data acquisition. It was replaced on 11 January
  2019.
- `FC` and `LE` of 30 December 2018 to 10 January 2019 are removed by hand at Level 3.2.
- From 20 to 26 December 2018, after work on the LI-7200, the instrument boom was not fixed in
  position. The sonic anemometer could move with the boom. `H` of these days is removed by hand.

### Wrong calibration gas, December 2017 to March 2019 {#wrong-calibration-gas-december-2017-to-march-2019}

- The CO2 concentrations from 14 December 2017 to 15 March 2019 were calibrated against the wrong
  reference gas. The bico conversion of the raw data applied the correction, a factor of 0.974 on
  the concentration. Thus `FC` is corrected. Nothing is removed.

### Deprecated versions

| Version | `HS50-IRGA72_FF-202101` | `HS50-IRGA72_FF-201902` |
| --- | --- | --- |
| Level-1 ID | Level-1_DIIVE-20210607-093447 | Level-1_ID2019-01-15T155533 |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2018 (complete year) | 2018 (complete year) |
| Instruments | HS50, IRGA72 | HS50, IRGA72 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 7.0.6 (Level-1), [BICO](https://gitlab.ethz.ch/holukas/bico) v0.5.1, [FLUXRUN](https://gitlab.ethz.ch/holukas/fluxrun) v0.5.0, [diive](https://github.com/holukas/diive) v0.19.0-alpha, [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.85, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.2.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1) | 6 May 2019 (Level-1) |
| Notes | Fluxes of these periods were removed because of the IRGA72 flow rate (in FP2021 they were removed in the Level-2 fluxes): CO2 flux 19 May to 6 Jun 2018; water fluxes (H2O flux, LE, ET) 13 May to 6 Jun 2018 (in FP2021 only needed for LE). Corrected for the [Wrong Calibration Gas](https://www.swissfluxnet.ethz.ch/index.php/documentation/wrong-calibration-gas-2017/). Updated during the creation of the PI dataset. Flux levels: [Flux Processing Chain](https://www.swissfluxnet.ethz.ch/index.php/data/ecosystem-fluxes/flux-processing-chain/). | Known issues: (1) not corrected for the [Wrong Calibration Gas 2017](https://www.swissfluxnet.ethz.ch/index.php/documentation/wrong-calibration-gas-2017/) issue, which was unknown at the time; affected periods: [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/). (2) The flow of the LI-7200 was obstructed from 31 May to 7 June 2018. This gives faulty CO2 and H2O fluxes. A quality check found this problem in February 2019. Users of this version should flag that period as 2 or set it to missing. |

***
## 2017

### Deprecated versions

| Version | `HS50-IRGA72-IRGA75_FF-202101` | `FF-201902` |
| --- | --- | --- |
| Level-1 ID | Level-1_DIIVE-20210606-105902 (merged results from Level-1 IRGA72 fluxes and Level-1.1 IRGA75 fluxes), Level-1_2017_1_2_IRGA72_FR-20210423-160035, Level-1.1_2017_IRGA75_DIIVE-20210606-105901 | Level-1_ID2018-03-02T095006 |
| Level-1.1 ID | only IRGA75: [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) |  |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2017 (complete year) | 2017 (only IRGA72 used, complete year) |
| Instruments | HS50, IRGA75, IRGA72 | HS50, IRGA72 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 7.0.6 (Level-1), [BICO](https://gitlab.ethz.ch/holukas/bico) v0.5.1, [FLUXRUN](https://gitlab.ethz.ch/holukas/fluxrun) v0.5.0, [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (merged Level-1 IRGA72 and Level-1.1 IRGA75 fluxes for the full FLUXNET Warm Winter 2020 dataset) | 23 May 2019 (Level-1) |
| Notes | IRGA72 fluxes are prioritized. The few gaps in the IRGA72 fluxes were filled with IRGA75 fluxes (corrected for self-heating) where these were available. Separate Level-1 fluxes for IRGA72 and IRGA75 are available in HS50-IRGA72-IRGA75_FF-202101, and Level-1.1 fluxes for IRGA75. The short period at the end of the year affected by the [Wrong Calibration Gas](https://www.swissfluxnet.ethz.ch/index.php/documentation/wrong-calibration-gas-2017/) is corrected. Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. Flux levels: [Flux Processing Chain](https://www.swissfluxnet.ethz.ch/index.php/data/ecosystem-fluxes/flux-processing-chain/). | Known issues: not corrected for the [Wrong Calibration Gas 2017](https://www.swissfluxnet.ethz.ch/index.php/documentation/wrong-calibration-gas-2017/) issue, which was unknown at the time; affected periods: [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/). The issue affects only about the last 2 weeks of December. Its impact on CO2 budgets is almost zero, so a correction is possibly not worthwhile. Not all details of this upload are available. The file in the database upload indicates that the IRGA72 fluxes were uploaded. Some files are missing in the output folder (the converted raw data csv files and the raw data csv plots). The Level-2 fluxes are missing, but data were uploaded. There was no log file, so the versions of FCT and EddyPro used are unknown (probably FCT 0.74, EP 6.1.0). |

***
## 2016

### Start-up of the LI-7200 in 2016 {#start-up-of-the-li-7200-in-2016}

- The LI-7200 (`IRGA72`) was installed from 11 to 22 January 2016. During the installation, water
  in the filter lowered the fluxes.
- From 30 January to 26 May 2016, the logged sample flow repeatedly fell from about 13 to about
  1.5. It fell six times in February, each time for a few hours to two days. From 1 March, the low
  flow continued without a break. On 26 May, the fieldbook records that the inlet filter was nearly
  fully blocked. It also records a lot of water in the filter after the cell. After the removal of
  the filter, the flow was normal again from 08:15.
- At this flow, `LE` was close to zero: in February its daytime median was 1.4 W m-2, against 20
  at normal flow. `FC` scattered less, with a nighttime median of 0.1 µmol m-2 s-1, against 1.2 at
  normal flow. From March, the CO2 mixing ratio in the cell rose to up to 500 µmol mol-1. `H`,
  from the sonic anemometer alone, is not affected.
- `FC` and `LE` are removed by hand at Level 3.2 in these periods (`TIMESTAMP_MIDDLE`, both ends
  included). The periods include the records at the edges, while the flow fell or recovered. `H`
  is kept.
  - 11 to 22 January
  - 2016-01-30 22:45 to 2016-02-02 19:45
  - 2016-02-03 14:15 to 16:45
  - 2016-02-04 20:15 to 2016-02-06 09:15
  - 2016-02-15 00:45 to 2016-02-16 06:15
  - 2016-02-20 16:45 to 2016-02-22 14:15
  - 2016-02-29 07:45 to 21:15
  - 1 March to 2016-05-26 07:45
- `LE` is also removed from 23 January to 29 February 2016, between the low-flow periods. The
  LI-7500 measured in parallel. In this period, the H2O flux of the LI-7200 does not follow that of
  the LI-7500 (slope 0.04, r 0.17), and `LE` is far too low. FP2026.1 still contains these values.

![CH-LAE 2016: low sample flow of the LI-7200 from 30 January to 8 March 2016. From top: CO2 flux, LE and H, incoming shortwave radiation, flow rate, CO2 mixing ratio in the cell. Shaded: the periods removed by hand](images/CH-LAE_2016_IRGA72_low_flow_Feb2016.png)

### Deprecated versions

| Version | `HS50-IRGA72-IRGA75_FF-202101` | `FF-201902` |
| --- | --- | --- |
| Level-1 ID | Level-1_DIIVE-20210606-105901 (merged results from Level-1 IRGA72 fluxes and Level-1.1 IRGA75 fluxes), Level-1_2016_2_3_IRGA72_FR-20210424-013350, Level-1.1_2016_IRGA75_DIIVE-20210606-105901 | Level-1_ID2017-02-10T101729 |
| Level-1.1 ID | only IRGA75: [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2016 (complete year) | 2016 (only IRGA75 used, complete year) |
| Instruments | HS50, IRGA75, IRGA72 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 7.0.6 (Level-1), [BICO](https://gitlab.ethz.ch/holukas/bico) v0.5.1, [FLUXRUN](https://gitlab.ethz.ch/holukas/fluxrun) v0.5.0, [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (merged Level-1 IRGA72 and Level-1.1 IRGA75 fluxes for the full FLUXNET Warm Winter 2020 dataset) | 23 May 2019 (Level-1) |
| Notes | IRGA72 fluxes are not available for the first few months of the year. These gaps, and other IRGA72 gaps through the rest of the year, were filled with IRGA75 fluxes (corrected for self-heating) where these were available. Separate Level-1 fluxes for IRGA72 and IRGA75 are available in HS50-IRGA72-IRGA75_FF-202101, and Level-1.1 fluxes for IRGA75. Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. Flux levels: [Flux Processing Chain](https://www.swissfluxnet.ethz.ch/index.php/data/ecosystem-fluxes/flux-processing-chain/). | No self-heating correction was applied to the Level-1 fluxes. Not all details of this upload are available. The file in the database upload indicates that the IRGA75 fluxes were uploaded. |

***
## 2015

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-10T163549 | Level-1_ID2016-06-10T163549 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2015 (complete year) | 2015 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1, for the FLUXNET2015 dataset) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. As for other sites, the 2015 fluxes were uploaded for the FLUXNET2015 dataset in 2016. But that dataset generally includes fluxes only up to and including 2014, so it did not include them. They were included later, in the update of the dataset during the data collection for the drought study in 2019. |

***
## 2014

![The research site CH-LAE on 17 Apr 2014. Photo: Grassland Sciences Group, ETH Zurich](images/CH-LAE_2014_2014-04-17_panorama_IMAG0013-14.jpg)

### Periods removed by hand {#removed-by-hand-2014}

- **9 to 12 November and 24 November to 7 December 2014, `IRGA75` (current processing)**: fog and rime as in
  [December 2004](#removed-by-hand-2004), at 99 % relative humidity. Nighttime `NEE` reached
  −17 µmol m-2 s-1, `LE` was erratic, and AGC values reached 94. `NEE`, `LE` and `H` of these days
  are removed by hand at Level 3.2.

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-10T163622 | Level-1_ID2016-06-10T163622 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2014 (complete year) | 2014 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. |

***
## 2013

### Shifted timestamps in July 2013

- **Affected raw files**: `2013070615.b02` to `2013071214.b00`, inclusive.
- The start times in the names of these raw files are 7 hours late. The fieldbook entry of
  12 July 2013 records that the clock of the data acquisition (MOXA) was wrong. At 16:44, the clock
  was changed from 22:43:50 to 15:44. In the Level-1 fluxes of 7 to 11 July, `H` lags the incoming
  shortwave radiation by 7 hours.
- The original raw files still carry the wrong names (checked July 2025). To correct the shift
  before the flux calculation, rename the files after their conversion to ASCII with bico. Subtract
  7 hours from the time in each name: for example, `2013070802.b00` becomes `2013070719.b00`.
  Repeat this for every new flux calculation of this period.
- **FP2021**: the shift was still present in the IRGA75 Level-1 fluxes and was corrected after the
  flux calculation. Between 2013-07-06 15:45 and 2013-07-12 23:45, the timestamps were shifted by
  about 14.5 hours (data at 2013-07-06 15:45 belong to 2013-07-06 08:15). The Level-1 data were
  shifted accordingly, and the transition day, 12 July 2013, was set to missing.
- **Current processing (`IRGA75`)**: the Level-1 run of 2013 used the files with their original names, so its
  fluxes still carry the 7-hour shift. The input notebook of the flux post-processing chain
  (`30_FLUX_POST-PROCESSING_CHAIN/IRGA75/00`) moves the flux records labelled 2013-07-06 15:15 to
  2013-07-12 19:45 (`TIMESTAMP_MIDDLE`) back by 7 hours. The records go into the 7 empty hours that
  the clock skipped. Afterwards, `H` follows the incoming shortwave radiation without lag. The
  half-hours of 12 July 2013 from 13:15 to 19:45 have no flux. Their raw data were overwritten when
  the clock was reset.

![CH-LAE 2013: Shifted timestamp in July 2013, flux version Level-3-4_FLUXNET2015-FN-20190607-beta-3](images/CH-LAE_2013_shifted_timestamp_Level-3-4_FLUXNET2015-FN-20190607-beta-3-min.jpg)

### Periods removed by hand {#removed-by-hand-2013}

- **16 to 23 November 2013, `IRGA75` (current processing)**: fog and rime as in
  [December 2004](#removed-by-hand-2004), at 99 % relative humidity. Nighttime `NEE` reached
  −17 µmol m-2 s-1, `LE` was erratic, and AGC values reached 94. `NEE`, `LE` and `H` of these days
  are removed by hand at Level 3.2.

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-10T163630c (corrected for the timestamp shift, see [Shifted timestamps in July 2013](#shifted-timestamps-in-july-2013)) | Level-1_ID2016-06-10T163630 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2013 (complete year) | 2013 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. Known issue: the timestamp is shifted for some days at the start of July 2013. |

***
## 2012

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-11T172208 | Level-1_ID2016-06-11T172208 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2012 (complete year) | 2012 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. |

***
## 2011

### LI-7200 measurements, September 2010 to July 2011 {#li-7200-measurements-september-2010-to-july-2011}

- An enclosed-path LI-7200 (head 72H-0126) measured at the tower beside the LI-7500 from
  **16 September 2010 to 20 July 2011**. The ISOFLUX project operated it. It formed a separate
  eddy-covariance system with its own sonic anemometer, a Gill R3-50. The LI-7200 interface unit
  logged the wind components and the sonic temperature of the R3-50 in the same files. A separate
  table on the Swiss FluxNet site page,
  [Setup Isoflux 2010-2011](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/#Setup_Isoflux_2010-2011),
  gives its two setup periods, `2010_1` and `2011_1`, and its notes `(1)` to `(4)`. The
  [setup table](#setup-ec) of the main system does not list this system.

  This instrument is separate from the `IRGA72` record, which starts with the installation of
  January 2016. The flux versions of 2010 and 2011 use the LI-7500 alone. Fluxes from this system
  are not computed yet.
- **Setup**, from the project notes of 2011: about 7 m horizontally from the LI-7500; 1 m unheated
  intake tube; flow 15 slpm. The processing code of 2011 uses a measurement height of 49 m. The
  main system is at 47 m. The R3-50 was aligned only roughly to north. The inner diameter of the
  tube is not documented.
- **Setup on the site webcam** (images below): the R3-50 stood on a vertical post at the tip of a
  horizontal boom. The LI-7200 sensor head stood upright on the same boom, about 1 m from the
  sonic post. The insulated intake tube ran from the top of the head, nearly horizontally, to the
  sonic post. It ended just below the lower transducer head of the sonic. An estimate from the
  image, with the 1 m tube as scale, gives the position of the inlet. The inlet was about 0.2 m
  below the centre of the sonic measurement volume. Horizontally, it was within about 0.1 m of the
  axis of this volume. The separation is not documented otherwise. The orientation of the boom
  cannot be read from the images.
- **Data**: 20 Hz raw files of 30 min (LI-COR text format), from 16 September 2010 16:10 to
  20 July 2011 11:58 by the analyser clock. About 99.5 % of the half-hours are complete. The
  longest gap, 8.7 h, is on 15 February 2011. A search of the working data and the site's raw
  files in November 2026 found no files. The files were found in December 2026.
- **Events in the record** (fieldbook, project notes and the data themselves):
  - 23 October 2010, about 21:30, to 16 December 2010: the inlet temperature sensor failed. The
    cell temperature reads about 4 K high in this period. This error biases the mole fractions by
    about 1.5 % until the cell temperature is recomputed from the outlet temperature. The same
    failure recurs from 15 July 2011, 12:30, until the removal.
  - 16 December 2010: reference measurement and calibration of the LI-7500 and the LI-7200 (6 h
    gap); new calibration coefficients of the LI-7200.
  - 3 May 2011: LI-7200 serviced (measurement path cleaned, pre-filter replaced); data
    downloaded.
  - 30 June 2011: data downloaded.
  - 20 July 2011: removed from the tower around noon and calibrated in the laboratory the same
    afternoon. The webcam shows the sonic and the LI-7200 in place at 09:30 and removed at 16:30.
    The zero check read -7.6 ppm CO2. The span coefficients changed by 3 % (CO2) and 14 % (H2O)
    relative to December 2010. The fieldbook records no removal. E-mails of 23 June and 18 July
    2011 planned an LI-7200 for the Davos tower. It is not documented which unit they refer to.
- **Gas input for the flux calculation** (decided 16 December 2026): the fluxes are computed from
  the CO2 and H2O molar densities that the LI-7200 logged. EddyPro converts them sample by sample
  to dry mole fractions. For this conversion, it uses the cell pressure, and the outlet
  temperature as cell temperature.

  The dry mole fractions in the same files are not used. The analyser computed them with its cell
  temperature, a weighted mean of the inlet and outlet sensors. The inlet sensor was failed from
  23 October to 16 December 2010, 16-17 March 2011, 12-13 July 2011 and 15-19 July 2011. In these
  periods, the cell temperature reads about 4 K high. The logged mole fractions, and fluxes
  computed from them, are then about 1.5 % high. The molar densities do not depend on the cell
  temperature.

  The outlet temperature is used throughout, so no period has to be split at the failures. Where
  the inlet sensor worked, the two temperatures differ by a few tenths of a kelvin. This
  difference changes the mole fractions by less than 0.05 %. The processing code of 2011 also
  recomputed the failure periods from the outlet temperature.
- **Analyser clock**: the clock of the LI-7200 was not synchronised with the main system. Against the
  main system, it was between 11 min behind and 34 min ahead, with 4 jumps. The final ISOFLUX runs use
  time-corrected copies of the raw files, on the time base of the main system:
  [Level-0, clock of the IRGA72-ISOFLUX system](L0.md#isoflux-clock).
- **Main system in the same period**: on 15 March 2011, a new MOXA was installed, and the sonic
  anemometer still had problems (fieldbook). These problems concern the HS-50 of the main system,
  not the R3-50. The binary files of the main system from 15 March to 3 June 2011 carry a wrong
  value in their header. To process them, set the number of records per hour by hand (fieldbook,
  3 June 2011).

![CH-LAE 2011: the ISOFLUX system on the site webcam, 14 March 2011, 09:30. At the end of the boom, top right: the Gill R3-50 on its post and, about 1 m from it, the upright LI-7200 sensor head with the insulated intake tube running to the sonic. The date stamp printed in the image is wrong. The date is from the archive file name. Photo: site webcam](images/CH-LAE_2011_isoflux_webcam_2011-03-14.jpg)

![CH-LAE 2011: detail of the image above. Left: the Gill R3-50; right: the LI-7200 sensor head; the intake tube ends next to the sonic post, just below the lower transducer head. Photo: site webcam](images/CH-LAE_2011_isoflux_webcam_2011-03-14_detail.jpg)

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-10T163655 | Level-1_ID2016-06-10T163655 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2011 (complete year) | 2011 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. |

***
## 2010

### LI-7200 at the tower from September 2010 {#li-7200-at-the-tower-from-september-2010}

- A separate eddy-covariance system measured beside the LI-7500 from 16 September 2010 to
  20 July 2011. It had an enclosed-path LI-7200 and a Gill R3-50 sonic. Its setup is in a separate
  table, [Setup Isoflux 2010-2011](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/#Setup_Isoflux_2010-2011).
  Its installation is not in the fieldbook.
- The site webcam first shows the sonic and the LI-7200 at 15:30 on 16 September 2010. In the
  earlier images, the camera points elsewhere. The first raw file, a test during the installation,
  starts at 15:24. The fieldbook entry of 16 December 2010 records a reference measurement and
  calibration of the LI-7500 and the LI-7200. The section
  [2011](#li-7200-measurements-september-2010-to-july-2011) gives the setup, data and events.

![CH-LAE 2010: the ISOFLUX system on the site webcam on the day of its installation, 16 September 2010, 15:30. Top right: the Gill R3-50 and the LI-7200 at the end of the boom. Photo: site webcam](images/CH-LAE_2010_isoflux_webcam_2010-09-16.jpg)

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-10T163705 | Level-1_ID2016-06-10T163705 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2010 (complete year) | 2010 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. |

***
## 2009

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-10T163717 | Level-1_ID2016-06-10T163717 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2009 (complete year) | 2009 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. |

***
## 2008

### Quantum cascade laser, May and June 2008 {#qcl-2008}

- A closed-path quantum cascade laser absorption spectrometer (QCLAS, Aerodyne Research) measured
  beside the LI-7500 from **16 May to 17 June 2008**. An ETH isotope project operated it. It
  measured the three main CO2 isotopologues (12C16O2, 13C16O2, 12C16O18O) at 10 Hz. Sturm et al. [-@sturm_eddy_2012]
  describe the campaign. The [setup table](#setup-ec) lists the analyser as `QCL-ISO` in `2008_2`.
  In `2008_3`, its data block is still in the raw files, but it is empty.
- **Setup**, from Sturm et al. [-@sturm_eddy_2012]:
  - Inlet next to the sonic anemometer at 47 m. The distance from the sonic is not published.
  - Tube with 15 mm outer diameter to a building at the tower base, about 60 l min-1, turbulent
    flow. The tube length is not published.
  - A sub-sample of 5 l min-1 went through a membrane drier into the sample cell (300 ml, 70 hPa).
    **The sample air was dried, so the CO2 values are dry mole fractions.**
  - Time lag about 6 s. High-frequency loss about 0.7 % of the CO2 flux against the open path.
  - Calibration every hour: 5 min with a dilution series and two calibration gases on the WMO
    scale, then 55 min of sample air.
  - The detectors were cooled with liquid nitrogen, refilled once a day. The first hour after a
    refill is not usable.
  - The fieldbook gives the installation of the system and of an additional air intake on
    14 May 2008. For this work, the EC boom was pulled in. The removal was on 17 June 2008.
- **Data in the raw files**: the QCL is an extra data block of the sonicread files (`QCL-ISO`). The
  columns are 12C16O18O, 12C16O2, 13C16O2, `CO2_CALIBRATED`, d13C and d18O. Each value is logged
  twice in the 20 Hz record.
  - bico from 18 December 2026: columns `[QCL-ISO]`, CO2 in µmol mol-1, d13C and d18O in per mil.
  - Older conversions: columns `[QCL-L2]`, raw integers with the wrong unit nmol mol-1 in the
    header. `CO2_CALIBRATED` times 1e-4 gives ppm.
- **Calibration in the record**: the record also holds the calibration of the QCL (zero air, a
  dilution series, two calibration gases, a control standard), about 5 min each time. Usually the
  calibration starts 61 to 120 s after the full hour. From 22 to 30 May 2008, a second calibration
  starts at the same time after the half hour; the paper gives only the hourly calibration. Most
  values are between 300 and 550 ppm, so a plausibility limit does not remove them. The script
  `workflow/00_L0_CHECKS/QCL-ISO/01_QCL-ISO_mask_calibration_2008.py` writes copies of the
  converted files in which the QCL gas columns of these records are -9999. All other fields and all
  records are unchanged. In a half-hour with a calibration, the mask removes a median of 18.6 % of
  the records (run of 21 December 2026, 10.2 % of all records).
- **EddyPro settings of the QCL** (`instr_3` in the `.metadata` files of the QCL projects,
  21 December 2026). The paper does not give all values, so some are estimates:
  - Tube length 50 m: estimate. The length is not published. The inlet is at 47 m, and the tube
    goes to the tower base.
  - Tube inner diameter 11 mm: calculated from the published flow (about 60 l min-1) and Reynolds
    number (about 8000). With Re = 4ṁ / (π d μ), a mass flow ṁ of 1.2 × 10^-3^ kg s-1 and
    μ = 1.8 × 10^-5^ Pa s, d is 10.6 mm. This agrees with the outer diameter of 15 mm. Re does not
    change with the pressure in the tube if the flow is given at standard conditions.
  - Flow rate 60 l min-1 and time constant 0.25 s (cell residence time): Sturm et al.
    [-@sturm_eddy_2012].
  - Separation from the sonic 20 cm north, 0 cm east, 0 cm vertical: estimate. The paper says only
    that the inlet was next to the sonic.
  - Nominal time lag 6 s: Sturm et al. [-@sturm_eddy_2012]. The raw data give 6.1 s, and 8.1 s in
    the first week.

  The open-lag run finds the lag in a window of 0 to 20 s, so these values do not change the lag.
  They change the spectral correction, and with it the flux. The CO2 is a dry mole fraction
  (`mixing_ratio`), so the open-lag run uses no H2O and no WPL term.
- **Coverage of the QCL CO2** (all records of the converted files, December 2026): from 16 May 2008
  17:52 to 17 June 2008. On most days, 96 to 100 % of the records are valid. The block is empty on
  25 May and 2 June, and partly filled on 26, 29 and 30 May and on 3 June. The published fluxes
  start on 22 May 2008. The time lag in the first week is longer, about 8 s.
- **Published comparison**: from 22 May to 17 June 2008, the total CO2 flux of the QCLAS agrees
  with the LI-7500 flux with only the density (WPL) correction:
  QCLAS = 1.023 × LI-7500 + 1.11 µmol m-2 s-1, R² = 0.988 (Sturm et al. [-@sturm_eddy_2012]).
  The LI-7500 flux had no self-heating correction.
- **Use in this product**: the QCL fluxes are not part of the product. The QCL is a closed-path
  reference for the open-path correction of the LI-7500
  ([Tests against closed-path references](L1.1_Reference_Tests.md#qcl-references)). It has no H2O
  channel, so it cannot check the H2O of the LI-7500.

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-13T134346 | Level-1_ID2016-06-13T134346 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2008 (complete year) | 2008 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. 2008_1 and 2008_4 were calculated in the same run (same raw binary file format). 2008_2 and 2008_3 used the spectral assessment file from 2008_1_4. |

***
## 2007

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-11T173003 | Level-1_ID2016-06-11T173003 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2007 (complete year) | 2007 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. |

***
## 2006

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-11T172802 | Level-1_ID2016-06-11T172802 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2006 (complete year) | 2006 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. |

***
## 2005

### Quantum cascade laser, October and November 2005 {#qcl-2005}

- A closed-path quantum cascade laser absorption spectrometer (QCLAS, Aerodyne Research) of Empa
  measured N2O, CO2 and H2O at 5 Hz beside the LI-7500 in October and November 2005. It was a
  CarboEurope IP field test for N2O fluxes. Eugster et al. [-@eugster_methodical_2007] describe the campaign.
  The [setup table](#setup-ec) lists the analyser as `QCL-L2` in `2005_2` and `QCL-L` in `2005_3`.
- **Setup**, from Eugster et al. [-@eugster_methodical_2007]:
  - Inlet 0.2 m horizontally from the sensor head of the sonic anemometer, at 47 m.
  - 55 m PVC tube, 14 mm inner diameter, 149 l min-1, turbulent flow. Then 3 m Teflon tube, 4 mm
    inner diameter, 6 l min-1, to the sample cell (0.5 l, 65 hPa).
  - Time lag about 4 s. Time constant of the full system 0.45 s.
  - Calibration every 30 min with nitrogen and a reference air. Each calibration leaves a gap of
    about 50 s at the half-hour mark.
- **The CO2 channel is a weak reference**:
  - The analyser measured CO2 on the 13CO2 line (2242.90 cm-1), not on 12CO2.
  - It was not calibrated for CO2. Against the LI-7500, its level drifts by up to 36 ppm.
  - The values are probably not dry mole fractions. The analyser measured H2O, but the H2O was
    not used to convert the values.
- **Data in the raw files** (field notebook and all records of the converted files, December 2026):
  - The QCL was connected on 30 September 2005, 11:58 CET.
  - Until 11 October 2005, 11:38 (`2005_2`), the files contain a second copy of the LI-7500 record
    in place of the QCL data: the bytes are the same in all records tested. `2005_2` has no QCL
    data. bico from 18 December 2026 names these columns `IRGA75_COPY_*_[QCL-L2]`; older
    conversions name them `_MAYBE_*_[QCL-L2]`.
  - The QCL data are valid from 12 October 2005, 08:55 CET, to 4 November 2005. From 5 November,
    the block has no valid values; on 11 November, it is empty. `2005_3` ends on 12 November.
  - bico from 18 December 2026: `N2O`, `CO2` and `H2O_[QCL-L]` in nmol mol-1, µmol mol-1 and
    mmol mol-1. Older conversions: `N2O_DRY`, `CO2_DRY` and `H2O_DRY`; `CO2_DRY` times 1e-3 gives
    ppm. Each value is logged four times in the 20 Hz record. The calibration every 30 min shows
    as missing values (status 8), so no mask is needed.
  - The last file with QCL data, `2005110412.b29`, ends on 4 November 2005 at 17:00. 97 % of its
    QCL values are valid.
- **EddyPro settings of the QCL** (`instr_3` and columns 20 and 21 in the `.metadata` file of the
  open-lag project, 21 December 2026):
  - Tube 55 m, inner diameter 14 mm, flow 149 l min-1: Eugster et al. [-@eugster_methodical_2007].
    EddyPro takes only one tube, so the 3 m Teflon tube to the cell is not in the settings.
  - Time constant 0.3 s: the value of the instrument (Eugster et al. [-@eugster_methodical_2007]).
    EddyPro calculates the attenuation in the tube from the tube settings, so the setting does not
    use the 0.45 s of the full system.
  - Separation from the sonic 20 cm north, 0 cm east, 0 cm vertical. The distance of 0.2 m is
    published; the direction is an estimate.
  - Nominal time lag 4 s: Eugster et al. [-@eugster_methodical_2007]. The raw data give 3.55 s.
  - CO2 (column 20) is a wet mole fraction (`mole_fraction`, ppm), because the H2O was not removed.
    The QCL H2O (column 21, `mole_fraction`, mmol mol-1) is in the metadata for the dilution term
    of the sensitivity check. As in 2008, the open-lag run uses no H2O and no WPL term.

  The open-lag run finds the lag in a window of 0 to 20 s, so these values do not change the lag.
  They change the spectral correction, and with it the flux.
- **Published comparison**: the H2O fluxes of the QCLAS and the LI-7500 correlate (r² 0.82). The
  LI-7500 flux is about 13 % higher (LI-7500 = 0.14 + 1.13 × QCLAS, mmol m-2 s-1). No CO2 flux
  comparison is published. The published N2O fluxes cover 12 October to about 5 November 2005
  (1107 half-hours). This agrees with the valid QCL data in the raw files.
- **Use in this product**: the QCL fluxes are not part of the product. Because of the CO2 channel,
  the period is only a sensitivity check for the open-path correction
  ([Tests against closed-path references](L1.1_Reference_Tests.md#qcl-references)).

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-13T160226 | Level-1_ID2016-06-13T160226 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2005 (complete year) | 2005 (complete year) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. 2005_1 and 2005_4 were calculated in the same run (same raw binary file format). 2005_2 and 2005_3 were calculated in the same run (same raw binary file format) and used the spectral assessment file from 2005_1_4. |

***
## 2004

### Periods removed by hand {#removed-by-hand-2004}

- **1 to 15 December 2004, `IRGA75` (current processing)**: fog and rime on the open-path analyser and the
  sonic anemometer, at about −2 °C, 97 to 99 % relative humidity and little wind.
  - Nighttime `NEE` was −10 to −20 µmol m-2 s-1, with a positive nighttime sensible heat flux.
    From 10 December, the AGC was 94.
  - Nighttime `LE` fell to −20 to −50 W m-2, and daytime `LE` became negative. Nighttime `H` rose
    to +7 to +24 W m-2. The sonic anemometer is shared, so rime on it affects all three fluxes.
  - The values passed the automatic tests because the error lasted for days. `NEE`, `LE` and `H`
    of these days are removed by hand at Level 3.2.

### Deprecated versions

| Version | `HS50-IRGA75_FF-201606` | `FF-201606` |
| --- | --- | --- |
| Level-1 ID | Level-1_ID2016-06-11T172228 | Level-1_ID2016-06-11T172228 |
| Level-1.1 ID | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) | none (no self-heating correction applied) |
| Level-4 IDs | [CH-LAE FP2021 (2004-2020)](https://www.swissfluxnet.ethz.ch/index.php/documentation/ch-lae-fp2021-2004-2020/) (PI dataset); [Level-3-4_FLUXNET-WW2020_RELEASE-2022-1_FN-20220209](https://www.icos-cp.eu/data-products/2G60-ZHAK) | Level-3-4_FLUXNET2015-FN-20161021_2004-2014; Level-3-4_FLUXNET2015-FN-20190607-beta-3_2004-2018; Level-3-4_FLUXNET2015-WW2020-FN-20201217_beta-3_2004-2020.06 |
| Setup | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) | [Setup since 2004](https://www.swissfluxnet.ethz.ch/index.php/sites/ch-lae-laegeren/data-ch-lae/ec-raw-binary-format-ch-lae/) |
| Period | 2004_1 (complete year since the start of measurements) | 2004_1 (complete year since the start of measurements) |
| Instruments | HS50, IRGA75 | HS50, IRGA75 |
| Scripts | [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [diive](https://github.com/holukas/diive) v0.19.0-alpha, [SCOP](https://gitlab.ethz.ch/holukas/scop) v0.1 (self-heating correction), [ReddyProc](https://cran.r-project.org/web/packages/REddyProc/index.html) 1.2 (post-processing PI dataset) | [FCT](https://gitlab.ethz.ch/holukas/fct-flux-calculation-tool) 0.74, [EddyPro](https://www.licor.com/env/products/eddy_covariance/eddypro) 6.1.0 (Level-1), [FQC](https://gitlab.ethz.ch/holukas/fqc-flux-quality-control) (Level-2) |
| FLUXNET upload | 09 Jun 2021 (Level-1.1) | 30 Jun 2016 (Level-1) |
| Notes | Updated during the creation of the PI dataset. Fluxes from the open-path LI-7500 (IRGA75) are corrected for self-heating. | No self-heating correction was applied to the Level-1 fluxes. |
