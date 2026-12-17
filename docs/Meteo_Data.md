# Meteo Data

The meteo data are thirteen products from the CH-LAE tower and the forest-floor soil profile.
Each product is a half-hourly file with value columns and provenance flags. All products run to
30 September 2026. This page describes
what all products have in common. Each variable has its own page, which gives its columns, units,
coverage, flag codes and known limitations.

## Pages for the individual variables

If an entry has no working link, the page or dashboard is not written yet. The variable is not
missing from the dataset.

: The per-variable pages and dashboards. {#tbl-meteo-pages}

| parameter | measures | page | dashboard |
|---|---|---|---|
| `SW_IN` | incoming shortwave radiation | [Incoming shortwave radiation at 47 m](Meteo_Data_SW_IN.html) | [`SW_IN`](dashboards/METEO_SW_IN_dashboard.html) |
| `TA` | air temperature at 47 m | [Air temperature at 47 m](Meteo_Data_TA.html) | [`TA`](dashboards/METEO_TA_dashboard.html) |
| `PPFD_IN` | photosynthetic photon flux density | [Photosynthetic photon flux density at 47 m](Meteo_Data_PPFD_IN.html) | [`PPFD_IN`](dashboards/METEO_PPFD_IN_dashboard.html) |
| `RH` | relative humidity | [Relative humidity at 47 m](Meteo_Data_RH.html) | [`RH`](dashboards/METEO_RH_dashboard.html) |
| `PA` | air pressure | [Air pressure at 47 m](Meteo_Data_PA.html) | [`PA`](dashboards/METEO_PA_dashboard.html) |
| `LW_IN` | incoming longwave radiation | [Incoming longwave radiation at 47 m](Meteo_Data_LW_IN.html) | [`LW_IN`](dashboards/METEO_LW_IN_dashboard.html) |
| `VPD` | vapour pressure deficit | [Vapour pressure deficit at 47 m](Meteo_Data_VPD.html) | [`VPD`](dashboards/METEO_VPD_dashboard.html) |
| `PREC` | precipitation | [Precipitation at 47 m](Meteo_Data_PREC.html) | [`PREC`](dashboards/METEO_PREC_dashboard.html) |
| `SWC` | soil water content, five depths | [Soil water content at the forest floor](Meteo_Data_SWC.html) | [0.05](dashboards/METEO_SWC_0.05_dashboard.html) / [0.1](dashboards/METEO_SWC_0.1_dashboard.html) / [0.2](dashboards/METEO_SWC_0.2_dashboard.html) / [0.3](dashboards/METEO_SWC_0.3_dashboard.html) / [0.5](dashboards/METEO_SWC_0.5_dashboard.html) m |
| `TS` | soil temperature, seven depths | [Soil temperature at the forest floor](Meteo_Data_TS.html) | [0.05](dashboards/METEO_TS_0.05_dashboard.html) / [0.1](dashboards/METEO_TS_0.1_dashboard.html) / [0.15](dashboards/METEO_TS_0.15_dashboard.html) / [0.2](dashboards/METEO_TS_0.2_dashboard.html) / [0.3](dashboards/METEO_TS_0.3_dashboard.html) / [0.5](dashboards/METEO_TS_0.5_dashboard.html) / [0.6](dashboards/METEO_TS_0.6_dashboard.html) m |
| `G` | soil heat flux, three plates | [Soil heat flux at the forest floor](Meteo_Data_G.html) | [`G`](dashboards/METEO_G_dashboard.html) |
| `SW_OUT` | outgoing shortwave radiation | [Outgoing shortwave radiation at 47 m](Meteo_Data_SW_OUT.html) | [`SW_OUT`](dashboards/METEO_SW_OUT_dashboard.html) |
| `LW_OUT` | outgoing longwave radiation | [Outgoing longwave radiation at 47 m](Meteo_Data_LW_OUT.html) | [`LW_OUT`](dashboards/METEO_LW_OUT_dashboard.html) |

Each dashboard is a standalone page for one exported series. It works offline. It shows
coverage and provenance, seasonality, distributions, extremes and trends. Where a reference
station exists, it also shows the comparison with that station. Each chart has a table view
behind it. If a product exports both a measured and a `_HOMOGENIZED` column, the dashboard
shows the homogenised column and names it at the top.

The dashboards and the calendar explorer are still built from the 2004-2025 product files. They
end in December 2025. For `RH` and `VPD`, they show the single column of that version. The
homogenised `RH` and `VPD` were added with the extension to September 2026.

## The merged file and FP2026.1

Notebook `99` joins all thirteen products onto one half-hourly index. The file is
`99_METEO_MERGED_2004-2026.09` (parquet and CSV):

- 398,832 records, 2004-01-01 00:15 to 2026-09-30 23:45;
- 61 columns: 31 data series and 30 flag columns.

The values are exactly the values that each product notebook exported. The merge does not
calculate or correct any value.

- All thirteen products run to 30 September 2026. On 3 December 2026, `08` to `13` (`PREC`,
  `SWC`, `TS`, `G`, `SW_OUT`, `LW_OUT`) were extended from 31 December 2025. Their 2004-2025
  values did not change, except for differences below 0.01 K (`TS`), 0.001 % VWC (`SWC`) and
  0.04 W m^-2^ (`G`). These differences come from one record, 2016-12-31 23:45.
- For `TS` and `G`, the merged file carries only the reconciled series: one per depth, and one
  plate mean. The individual channels and plates stay in the product files.

The file `99_METEO_MERGED_2004-2026.09_INFO.md` is written beside the data. It lists every
column with its unit, range and flag codes. It also gives the reason for the gaps in each
series. Use the column list in that file. This page does not repeat it.

**FP2026.1 carries all 61 meteo columns** of the merged file, cut to the FP2026.1 period
(1 January 2016 to 30 September 2026). FP2026.1 was built before `08` to `13` were extended.
For this reason, `PREC`, `SWC`, `TS`, `G`, `SW_OUT` and `LW_OUT` are empty in FP2026.1 from
January to September 2026. FP2026.2 is in progress. It covers 2004 to September 2026, with
all thirteen products complete. See [Dataset versions](Dataset_Versions.html).

## Calendar explorer

**[Every month of the record on one grid](dashboards/METEO_CALENDAR_explorer.html)**

The explorer shows one tile for each month. The colour of the tile shows the selected metric,
and a mark shows what was notable in that month. The grid has three resolutions: months,
meteorological seasons and single days. Only the daily raster does not split a spell at a
boundary.

- Open a month for its statistics against the calendar-month normal, its rank among the
  same month of the other years, and a calendar of its days.
- Open a day for its statistics, flags and diurnal course.

The explorer aggregates and compares the exported products. It does not correct any value. A
month with too few measured records gets no badge and no rank. The normal is a period average
over the whole record, not a stationary climate. For this reason, the explorer also shows the
trend of each calendar month, with the estimator, the coverage rule and the significance test.
The file is standalone and works offline.

## The meteo products

Each product notebook writes one file for each variable, as parquet and CSV. The numbers `01`
to `13` follow the order in which the notebooks can read one another. `02` and `03` read `01`,
`04` reads `02`, and `07` reads `02` and `04`. The documentation uses these numbers as short
names. The notebooks are in `workflow/10_METEO/30_PRODUCTS/` in the repository and under
[Notebooks](notebooks/index.html) on this site. Each notebook is linked under
[How they are built](#how-they-are-built).

Two conventions apply to every product.

**Timestamps are `TIMESTAMP_MIDDLE`, local standard time (UTC+01:00), on a continuous
30-minute index with no daylight saving.** The timestamp marks the middle of the averaging
period, so `09:15` covers 09:00 to 09:30.

**Apply the provenance flag before analysis.** For each record, the flag gives whether the
value was measured, corrected, reconstructed or modelled. `PA` is the only product without a
flag. `PA`, `LW_IN`, `SWC`, `G`, `SW_OUT` and `LW_OUT` are not gap-filled, so their gaps are
`NaN`.

: Meteo variables in the product files. Coverage is the share of the file's own period that
has a value. Flag columns are defined at every record. `<d>` is the depth in metres. {#tbl-meteo-vars}

| variable | unit | period | coverage | provenance flag |
|---|---|---|---|---|
| `SW_IN_T1_47_1_gfXG` | W m^-2^ | 2004-Sep 2026 | 100 % | `ISFILLED` |
| `TA_T1_47_1_gfXG` | °C | 2004-Sep 2026 | 100 % | `ISFILLED` + `SOURCE` |
| `TA_T1_47_1_HOMOGENIZED_gfXG` | °C | 2004-Sep 2026 | 100 % | `ISFILLED` + `SOURCE` |
| `PPFD_IN_T1_47_1_gfXG` | µmol m^-2^ s^-1^ | 2004-Sep 2026 | 100 % | `ISFILLED` |
| `RH_T1_47_1` | % | 2004-Sep 2026 | 100 % | `MISSING` + `SOURCE` |
| `RH_T1_47_1_HOMOGENIZED` | % | 2004-Sep 2026 | 100 % | `MISSING` + `SOURCE` |
| `PA_T1_47_1` | kPa | 2005-Sep 2026 | 98.9 % | none, gaps left in |
| `LW_IN_T1_47_1` | W m^-2^ | 2005-Sep 2026 | 98.7 % | `SOURCE`, gaps left in |
| `VPD_T1_47_1` | kPa | 2004-Sep 2026 | 100 % | `ISFILLED` + `SOURCE` |
| `VPD_T1_47_1_HOMOGENIZED` | kPa | 2004-Sep 2026 | 100 % | `ISFILLED` + `SOURCE` |
| `PREC_TOT_T1_47_1` | mm (30 min) | 2004-Sep 2026 | 99.4 % | `SOURCE` + `ISFILLED` |
| `PREC_TOT_T1_47_1_HOMOGENIZED` | mm (30 min) | 2004-Sep 2026 | 99.4 % | `SOURCE` + `ISFILLED` |
| `SWC_FF1_<d>_1`, depths 0.05 / 0.1 / 0.2 / 0.3 / 0.5 m | % VWC | 2004-Sep 2026 | 29-96 % | `SOURCE` |
| `SWC_FF1_<d>_1_HOMOGENIZED`, the four depths above 0.5 m | % VWC | 2004-Sep 2026 | 81-96 % | `SOURCE` |
| `TS_FF1_<d>_HOMOGENIZED_GAPFILLED`, depths 0.05 / 0.1 / 0.15 / 0.2 / 0.3 / 0.5 / 0.6 m | °C | 2004-Sep 2026 | 29-94 % | `METHOD` + `SUSPECT` |
| eighteen individual `TS_FF1_*` / `TS_PRF_FF1_*` channels | °C | 2004-Sep 2026 | 23-70 % | none, raw as screened |
| `G_FF1_0.05_<n>`, three plates | W m^-2^ | 2004-Sep 2026 | 71-96 % | `SOURCE` |
| `G_FF1_0.05_HOMOGENIZED`, the plate mean | W m^-2^ | 2004-Sep 2026 | 94.6 % | `NPLATES` |
| `SW_OUT_T1_47_1` | W m^-2^ | 2005-Sep 2026 | 98.8 % | `INSTRUMENT` + `SOURCE` |
| `LW_OUT_T1_47_1` | W m^-2^ | 2005-Sep 2026 | 98.1 % | `SOURCE`, gaps left in |

The table gives the flag names by their suffix. The full column is `FLAG_<variable>_<suffix>`.

### The derived columns

A `_HOMOGENIZED` or `_GAPFILLED` column is beside the measured column. It does not replace the
measured column, so the measured record stays available.

**`_HOMOGENIZED`** removes a step that a hardware change left in the values. The eras before
and after the change can then be compared. The column does not make either era more accurate.
It removes the change in the bias of the instrument, not the bias itself. Most homogenisations
rescale the earlier era to the level of the later era.

: Variables with a homogenised column. {#tbl-meteo-homogenized}

| variable | hardware change |
|---|---|
| `TA`, `RH` | probe and acquisition system replaced together in January 2016; probe replaced again in June 2026 |
| `VPD` | computed from `TA` and `RH` |
| `PREC` | acquisition system changed in 2018 |
| `SWC`, one per depth | soil profile replaced in 2020 |

`TA` also corrects the difference between the radiation shields of the probes. This difference
acts only in daylight. `RH` lifts the readings of the older probe in saturated air to 100 %.

**`_GAPFILLED`** means that a model produced some of the values. For `TS`, the model is a
regression on the other depths of the profile. The `METHOD` flag marks which values are
measured and which are modelled.

### Known limitations

Each variable page gives the limitations of its product under *Known limitations*. These are
the dates across which the record is not homogeneous, and the columns that are estimates and
not measurements. The page also says what a trend or period comparison over the series
contains besides the weather. @tbl-meteo-pages links every page.

Two limitations apply to a reference and not to a product. They occur on several pages:

- The MeteoSwiss Lägern station changed level in October 2010, when its instrumentation was
  rebuilt.
- The NABEL series on the same tower stops being an independent record in mid-2018.

Neither limitation changes a value in any file. But both change the meaning of a comparison
against those series.

### How they are built {#how-they-are-built}

Each measured product reads the quality-screened half-hourly record from the database. It
joins the older `mst` screening to the newer `diive` screening. If the variable was on the
affected logger, the product applies the shared 2012 repairs of the site. The product is
checked before it is written. `VPD` is the exception: `07` computes it from the products of
`02` and `04`.

Independent references validate the products. Where a product is filled, they also supply
much of the filling:

- MeteoSwiss Lägern, 2.5 km away;
- NABEL at 49 m on the same tower, until 2018;
- the MeteoSwiss gauge at Ehrendingen, for rain;
- for `PREC`, every MeteoSwiss station within 21 km.

The soil products have no external reference. They are checked against the other depths of
their own profile. [Meteo Product Chain](Meteo_Product_Chain.html) shows which product reads
which.

Each notebook documents its own decisions and the evidence for them:
[`01` `SW_IN`](notebooks/10_METEO/30_PRODUCTS/01_METEO_SW_IN_2004-2026.09.html),
[`02` `TA`](notebooks/10_METEO/30_PRODUCTS/02_METEO_TA_2004-2026.09.html),
[`03` `PPFD_IN`](notebooks/10_METEO/30_PRODUCTS/03_METEO_PPFD_IN_2004-2026.09.html),
[`04` `RH`](notebooks/10_METEO/30_PRODUCTS/04_METEO_RH_2004-2026.09.html),
[`05` `PA`](notebooks/10_METEO/30_PRODUCTS/05_METEO_PA_2005-2026.09.html),
[`06` `LW_IN`](notebooks/10_METEO/30_PRODUCTS/06_METEO_LW_IN_2005-2026.09.html),
[`07` `VPD`](notebooks/10_METEO/30_PRODUCTS/07_METEO_VPD_2004-2026.09.html),
[`08` `PREC`](notebooks/10_METEO/30_PRODUCTS/08_METEO_PREC_2004-2026.09.html),
[`09` `SWC`](notebooks/10_METEO/30_PRODUCTS/09_METEO_SWC_FF1_2004-2026.09.html),
[`10` `TS`](notebooks/10_METEO/30_PRODUCTS/10_METEO_TS_FF1_2004-2026.09.html),
[`11` `G`](notebooks/10_METEO/30_PRODUCTS/11_METEO_G_FF1_2004-2026.09.html),
[`12` `SW_OUT`](notebooks/10_METEO/30_PRODUCTS/12_METEO_SW_OUT_2005-2026.09.html),
[`13` `LW_OUT`](notebooks/10_METEO/30_PRODUCTS/13_METEO_LW_OUT_2005-2026.09.html), and
[`99`](notebooks/10_METEO/30_PRODUCTS/99_METEO_MERGED_2004-2026.09.html), the merge.
The unnumbered notebooks beside them export nothing. Each of them answers one question, for
example [`RADIATION_SENSOR_CONTINUITY`](notebooks/10_METEO/30_PRODUCTS/RADIATION_SENSOR_CONTINUITY.html).
The variable pages link the notebooks that apply to them.
