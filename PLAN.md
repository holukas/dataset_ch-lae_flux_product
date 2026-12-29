# Dataset plan

Working document: what the CH-LAE flux product is to contain, what exists today,
and what is still missing. It is the place to look when picking up the work again.

It lives at the repository root rather than in `docs/` because Quarto renders
every `.md` under `docs/` onto the public website, and this file is a working
document rather than part of the site.
When a section here settles it moves to the site — the variable inventory to
`docs/Variables.md`, the scope and coverage summary to `docs/Overview.md` — and
is deleted from this file so the two cannot drift apart.

Status vocabulary used throughout:

- **done** — exists, checked, and read by something downstream.
- **open** — planned, not started or not finished.
- **verify** — a fact this plan depends on that has not been established yet.
  Nothing marked `verify` may be quoted as settled in the published pages.


## 1. Releases

| release | period | gas analyser | state |
|---|---|---|---|
| `FP2026.1` | 2016 - Sep 2026 | `IRGA72` (LI-7200, enclosed path) | done, released 27 Oct 2026 |
| current processing | 2004 - Sep 2026 | `IRGA75` (LI-7500, open path) 2004-2015 + `IRGA72` from 2016 | not a release: both chains and the merges run 1 Nov 2026 with the current thresholds and `HAMPEL_3` (4.2); the LI-7500 years are under investigation |
| `FP2027.1` | meteo 2004-2025 (2026 when the year is complete) | as the current processing | planned: new meteo screening from 2020 (item 28, `ROADMAP.md` R7) |

`FP2026.2` was dropped as a release on 18 Dec 2026: it will not be finished, and the docs do not
name it. The docs describe the state of the chain after `FP2026.1` as the current processing
(`docs/Current_Processing.md`), not as a version. It differs from `FP2026.1` in the flux record only; the meteorological product is built once over
2004 - 30 Sep 2026 and serves both. The period was extended from 2025 in October
2026; section 3.1 lists which products have been carried along.

Features and corrections planned for later releases are in `ROADMAP.md` at the repository
root; the next steps for the current processing are in section 5.


## 2. Record boundaries

These are the periods the dataset can cover, and the reason each one starts and
stops. They bound every table below.

| record | period | note |
|---|---|---|
| `IRGA75` fluxes | 2004 - 12 Dec 2017, plus 17 Jan - 20 Mar 2019 | analyser removed Dec 2017; the 2019 window is the stand-in run `2019_3` |
| `IRGA72` fluxes | 11 Jan 2016 - 30 Sep 2026 | two physical LI-7200 units, exchanged inside the 2019 gap; the Level-0 record ends 2026-10-01 00:45 at the run boundary |
| tower meteorology, 47 m | 2004 - 30 Sep 2026 | `PA` and `LW_IN` start Sep 2005 with the CNR1 and the pressure sensor |
| soil profile FF1 | 2004 - 30 Sep 2026 | sensors replaced as a set on 19 Mar 2020, no overlap across the change; station outage 29 Jun - 4 Jul 2026 |
| radiometer | CNR1 Sep 2005 - Dec 2021, CNR4 from 14 Dec 2021 | logger constants updated 7 Jan 2022, 24 days later |

Setup periods, their notes and the unusable windows are in `docs/Yearly_Notes.md`
and are not repeated here.


## 3. Meteorological variables

### 3.1 In the dataset

One product notebook per variable in `workflow/10_METEO/30_PRODUCTS/`, joined by
`99_METEO_MERGED_2004-2026.09.ipynb` (all thirteen, all to Sep 2026) and documented on a page under
`docs/Meteo_Data.md`.

| variable | series | period | notebook | page | state |
|---|---|---|---|---|---|
| `SW_IN` | incoming shortwave, 47 m | 2004 - Sep 2026 | `01` | yes | done |
| `TA` | air temperature, 47 m | 2004 - Sep 2026 | `02` | yes | done |
| `PPFD_IN` | photosynthetic photon flux density, 47 m | 2004 - Sep 2026 | `03` | yes | done |
| `RH` | relative humidity, 47 m | 2004 - Sep 2026 | `04` | yes | done |
| `PA` | air pressure, 47 m | 2005 - Sep 2026 | `05` | yes | done |
| `LW_IN` | incoming longwave, 47 m | 2005 - Sep 2026 | `06` | yes | done |
| `VPD` | vapour pressure deficit, 47 m | 2004 - Sep 2026 | `07` | yes | done |
| `PREC` | precipitation | 2004 - Sep 2026 | `08` | yes | done |
| `SWC` | soil water content, 5 depths | 2004 - Sep 2026 | `09` | yes | done |
| `TS` | soil temperature, 7 depths | 2004 - Sep 2026 | `10` | yes | done |
| `G` | soil heat flux, forest floor, 3 plates | 2004 - Sep 2026 | `11` | yes | done |
| `SW_OUT` | outgoing (reflected) shortwave, 47 m | 2005 - Sep 2026 | `12` | yes | done |
| `LW_OUT` | outgoing (emitted) longwave, 47 m | 2005 - Sep 2026 | `13` | yes | done |

Six of these are re-formatted for EddyPro by
`40_EXPORTS/EDDYPRO_BIOMET_CH-LAE_2004-2026.09.ipynb` (`TA`, `RH`, `PA`, `SW_IN`,
`LW_IN`, `PPFD_IN`) and are the biomet input to the final flux runs. The export
reads them from `99_METEO_MERGED_2004-2026.09.parquet`, not from the six product
files, and exports the measured `TA` and `RH`, not the homogenised columns. Over
2004-2025 it differs from the 2025 file only in model fills and reconstructions
of `TA`, `SW_IN`, `PPFD_IN` and `RH` and in the probe half-hour of 16 May 2025;
the notebook asserts this and attributes each difference.

**Extension to 30 September 2026.** The Lägern reference
(`10_REFERENCE/MeteoSwiss_LAE_2004-2026.09`) and products `01` to `06`, the six
biomet inputs, now end at `2026-09-30 23:45` and are named `*_2004-2026.09`
(`05`, `06`: `*_2005-2026.09`). Their 2026
screening notebooks (`20_SCREENING/*/<VAR>_T1_47_1_2026.09`) are committed. What
the extension brought:

- **`02` and `04` carry a new probe history at 47 m.** A Campbell HygroVUE10
  replaced the CS215 on 5 June 2026 (source code `4`). The CS215 itself has two
  states besides normal operation: it read too warm in sun from autumn 2024 until
  it was handled on 16 May 2025, and it carried no daytime shield excess after
  that. Both notebooks put the HygroVUE10 era onto the CS215 level in their
  homogenised columns.
- **`04` now exports `RH_T1_47_1_HOMOGENIZED`**, and reads `02`'s measured and
  homogenised `TA` to build it. This is a new value-changing read: `04` must be
  re-run whenever `02` changes.
- **Re-run done.** `02`, `04` and `06` were re-run on 22 Oct 2026, in that order,
  and the `TA`, `RH` and `LW_IN` pages carry the numbers of that run. `04` (saturation
  ceiling of the MP101A, step 13), `07` and `99` were re-run on 29 Oct 2026.

`07` is extended: it exports `VPD_T1_47_1` from the measured `TA` and `RH` and
`VPD_T1_47_1_HOMOGENIZED` from their homogenised columns, and `99` merges both.

`08` to `13` were extended on 3 Dec 2026, with the OED and regional precipitation references and
`TS_FF1_SCREENED_30MIN`. Their 2004-2025 values are unchanged apart from differences of at most
0.01 K, 0.001 % VWC and 0.04 W m-2 that trace back to one record, 2016-12-31 23:45 (diive 0.93
resolves a duplicate there differently). Fits, factors and gap-filling models use complete years
only (`LAST_FULL_YEAR = 2025`). Found in 2026:

- `TS` 0.1 m: the primary `TS_FF1_0.1_2` reads 0.4-0.5 K warm against its depth-mate and neighbours
  from Oct 2025; flagged with `SUSPECT` code 2 (17,282 records), not corrected (decided 3 Dec 2026).
  Cause unknown; the 2025 values before October are within the checks.
- `SWC` 0.05 m ends on 26 Sep 2026 (failed reads from about 23 Sep), probable probe failure, no
  fieldbook entry yet. The 2026 screening limit `minval=15.65` lies close to real dry values (15.75).
- Both Campbell 109 thermistors at 0.05 m (`TS_FF1_0.05_3`, `_4`) show raised amplitude in 2026; not
  the primary, no effect on the product.
- `PREC` 2026 catch ratio is lower, mainly because more precipitation fell on cold days; liquid-day
  ratio within the normal range.

Not yet extended, still reading the `*_2025` files: `RADIATION_SENSOR_CONTINUITY`, `TA_HOMOGENIZATION_OPTIONS` and
`build_meteo_dashboard.py` (whose paths `build_calendar_explorer.py` imports). The
`90_OVERVIEW` notebooks `METEO_TA`, `METEO_SW_IN` and `METEO_VPD` read the `*_2004-2026.09`
products and cover 2004-2025; rerun 3 Dec 2026, unchanged. No overview exists for `08` to `13`.

Open method items from the review of the extended notebooks:

- `05`: the seasonal-cycle check of the tower-Lägern difference is not cut at
  `LAST_FULL_YEAR`, unlike the other yearly statistics of the notebook.
- `05`: the post-2016 departure from the barometric formula against Lägern keeps
  growing, -0.061 kPa in 2025 and -0.074 kPa in January to September 2026. Section 6.
- `03`: the `PPFD_IN` decline has not continued since 2024; 2025 and 2026 stay
  within the ordinary one-year change of the 2024 level. The `PPFD_IN` page has to
  say so.
- `06`: the overcast ceiling of summer 2026 falls to 0.93-0.95, below every
  earlier year. The notebook attributes it to an exceptionally dry and clear
  summer, not to the instrument; no action beyond the `LW_IN` page.

### 3.2 Recently added

`G`, `SW_OUT` and `LW_OUT` were added in September 2026 and are listed in 3.1. Their
methods live in the notebooks and on their `docs/Meteo_Data_*.md` pages; only what is
still unresolved is kept here, in section 6.

Three things about them are worth knowing before the next variable is added, because
each cost a wrong result first.

- **A field rename is not an instrument change, and the two need not coincide.** The
  archive renamed the `G` fields on 2011-12-31 while the measurement carried on
  unchanged for another three months; the acquisition actually changed in March and
  April 2012. A first version of `11` put the era boundary on the rename and pushed a
  visible artefact into the exported product. Derive an era boundary from the data and
  report the rename separately.
- **A provenance flag must be built from where the values ended up, not from where they
  started.** `12` shifted the August 2012 block onto its corrected time axis without
  moving the masks that record which screening supplied each value, and exported 31
  records under the wrong screening. Anything that moves data in time has to move its
  provenance with it.
- **A threshold derived from an effect size degenerates when the effect is zero.**
  Several checks in `12` and `13` compared a scatter against a fraction of the very
  departure they were testing, so they could not pass when the answer was "no
  difference". Derive a threshold from what the record does when nothing happened, and
  check that such years exist before relying on them: in `13` they do not, and the
  notebook says so rather than pretending otherwise.

### 3.3 Candidates, not yet decided

Measured at the site, plausible for the dataset, no decision taken. Listed so the
scope question is asked once rather than rediscovered.

| candidate | raw database field | note |
|---|---|---|
| `PPFD_OUT` | `PPFD_OUT_T1_47_1`, `PPFD_OUT_T1_47_2` | two sensors; a reflected-PAR channel (`PPFD_refl`) already exists in the 2004 program, so the record may predate the 2016 PAR LITE |
| `PPFD_DIF` | `PPFD_DIF_T1_47_1` | Delta-T BF2 sunshine sensor, total and diffuse PAR, from Aug 2004 |
| second `PPFD_IN` | `PPFD_IN_T1_47_2` | a second incoming sensor at the same level; decide whether it is a replicate or a replacement era |
| `NETRAD` | `NETRAD_FF1_2_1`, `NETRAD_NABEL_T1_49_1` | no tower-level net radiometer field; a 47 m `NETRAD` would be derived from the four components. Only the NABEL sensor is screened (2004-2018), and no product exists |
| `ALB` | derived, `SW_OUT`/`SW_IN` | both components are now products (3.1), so this costs nothing extra. `12` already computes the albedo as a diagnostic and reports a median of 0.112 |
| `WS`, `WD` | — | A100LK cup anemometer from Jan 2016; the sonic series is already in the flux output |
| `SWP` | — | MPS-2 and TEROS 21 water potential, FF1 and FF2; same 19 Mar 2020 generation change as `SWC` |
| subcanopy (`M1_2`) | `SW_IN_BC_M1_2_1`, `SW_OUT_BC_M1_2_1`, `LW_IN_BC_M1_2_1`, `LW_OUT_BC_M1_2_1`, `PPFD_IN_BC_M1_2_1` | a full four-component radiation set below canopy, plus PAR — a second measurement level, not a single variable |
| forest floor | `PPFD_IN_AVG_FF1_2_1`, `NETRAD_FF1_2_1` | the FF1 profile's own radiation |

The database field names above are read from listings cached in the outputs of
the `SW_IN`, `LW_IN`, `PPFD_IN` and `NETRAD` screening notebooks. Field existence
is not coverage: the first and last date of each has still to be checked.

Excluded by an existing decision: the **profile masts** (`T1_17.5`, `T1_35`,
`M2`, `M3`, `M4`). The dataset takes its meteorology from the 47 m level and the
forest floor. See `docs/Instrumentation.md`.


## 4. Fluxes

### 4.1 What the dataset publishes

| flux | from | state |
|---|---|---|
| `NEE` | CO~2~ flux plus storage, u*-filtered, gap-filled | `05_FPPC` (was `01_FPPC`), run on `IRGA72` 2016 - Sep 2026 and `IRGA75` 2004-2017 |
| `LE` | turbulent latent heat flux, no storage, no u* filter, gap-filled | `25_FPPC` (was `11_FPPC`), both analysers |
| `H` | turbulent sensible heat flux from the sonic, no storage, no u* filter, gap-filled | `35_FPPC` (was `15_FPPC`), both analysers |
| `GPP`, `RECO` | Level-4.2 partitioning of gap-filled `NEE` | not in FP2026.1 (decided 26 Oct 2026); run in both `05_FPPC` in the current processing |
| `ET` | derived from gap-filled `LE` in `25_FPPC` | both analysers |

`LE` and `H` follow Pastorello et al. (2020): they are turbulent fluxes without a
storage term and are not u*-filtered (decided 26 Oct 2026). The 2016-2024 chain
published storage-corrected `LE` and `H`; this version does not.

### 4.2 Chain status

Levels as defined in `docs/FPC.qmd`. The run-by-run progress of the flux
calculations (versions, settings, what has been run for which year) is logged in
the [flux progress sheet](https://docs.google.com/spreadsheets/d/1kltV0Vuh9L1IR_z9HWqLBzEKpT6-G7C3TUN7H6uvA4A/edit?gid=0#gid=0);
the table below summarizes it per level.

| level | what it does | `IRGA75` | `IRGA72` | site page |
|---|---|---|---|---|
| Raw | binary → ASCII (bico) | done | done | written |
| L0 | preliminary run, per setup period | done, 2004-2019 | done, **through Sep 2026** | written |
| L1 | final run, per setup period | re-run Oct 2026 (`FF-202610`, 19 runs); merged in `20_L1_FLUXES/98` (18 run files) | done, **2016 - Sep 2026** (re-run, 18 runs) | written, with `L1_EddyPro_Settings` |
| L1.1 | open-path correction (opco) | done: `30_.../IRGA75/00` (with the July 2013 clock shift) and `01` (opco without `VPD`), re-run 29 Oct 2026 | n/a | written |
| L2 | quality flags from L1 output | in `30_` chain | in `30_` chain | written |
| L3.1 | storage term added (`NEE` only) | in `30_` chain | in `30_` chain | written |
| L3.2 | outlier detection; u* threshold detection | in `30_` chain, with the manual fog removals; tests 5 and 6 (`NEGNIGHT`, `NEGNIGHTS`) relaxed to uncertainty-based limits in `05`, run 30 Oct 2026; u* detection in `30_.../USTAR_THRESHOLD_DETECTION_2004-2026.09` (item 18) | in `30_` chain; test 5 relaxed in `05`, run 30 Oct 2026; u* detection as for `IRGA75` | written |
| L3.3 | flags from three constant u* thresholds | `NEE`; current thresholds, run 1 Nov 2026 (item 18) | `NEE`; current thresholds, run 1 Nov 2026 (item 18) | written |
| L4.1 | gap-filling (XGBoost, MDS for comparison) | `NEE`, `LE`, `H` | `NEE`, `LE`, `H` | written |
| L4.2 | partitioning into `GPP` / `RECO` | run in `05` (current processing) | run in `05` (current processing only) | written |
| QCF | overall quality flag | — | — | written |

Both chains run on their full records (`IRGA72` 2016 - Sep 2026, `IRGA75` 2004-2017).
The `IRGA72` chain was re-run on 29 Oct 2026 on the new meteo merge: `NEE`, `H` and `GPP`
unchanged, `LE` keeps more half-hours with the wider absolute limits. The `IRGA75` chain
(`00`, `01`, `05`, `25`, `35`) was re-run the same evening. On the evening of 30 Oct 2026 both `05`
were re-run with the relaxed negative-night tests (item 11), together with `IRGA75/25` and `35`,
and the merges downstream after them (`IRGA72/99`, `IRGA75/99`, the stage merge, `80_FINALIZE/10`,
`90_OVERVIEW`). The test variants `T2`
(2004-2006) and `T3` (2012-2014) of `IRGA75/05` have been re-run with the relaxed tests (results
in item 11). On 1 Nov 2026 both chains (`05`, `25`, `35`, `99`) were re-run with the current
USTAR thresholds and `HAMPEL_3`, followed by the stage merge, `80_FINALIZE/10`, the USTAR
detection notebook and the `90_OVERVIEW` flux notebooks. The test variants `T1`-`T3` carry the
new thresholds but were not re-run.

### 4.3 Auxiliary flux-derived series to decide on

Storage terms (`SC`, `SLE`, `SH`), friction velocity `USTAR`, the u* threshold
actually applied, the per-level quality flags and `QCF`, and the sonic wind
series. These exist in the processing output; the decision is which of them the
published file carries and under which names. `docs/Variables.md` is the page
that will state it.


## 5. Where to continue

**Next steps (10 Nov 2026), in order, for the current processing.** Background in item 25. Items for later
releases are in `ROADMAP.md`.

1. **Further raw-data periods** (binaries, about 1.3 GB per month; convert with bico, then add to
   `research/reports/raw_hf_2026-11-09/hf_core.py` and run `hf_run.py` and `hf_analyse.py`). The
   binaries hold no LI-7200 of 2010-2011 (item 26), so these periods test the LI-7500 alone:
   - A. 1 Jul - 31 Aug 2008 (2008_1+4): matched summer middays after the switch.
   - B. 1 Jun - 31 Aug 2009 and 2010 (2009, 2010): step or ramp of the covariance deficit, hence
     the end date of the heat scale 0.6.
   - C. 1 Nov 2008 - 28 Feb 2009 (2008_1+4, 2009): winter density slope after the switch.
   - D. 1 Nov 2011 - 29 Feb 2012 (2011, 2012): the winter in which the density slope collapses.
   **Done 10 Nov 2026** (`results_out_ext/` in the data folder). Matched summer middays, `cov(w,c)`
   before opco: 2004-2007 -23.5 to -26.6, 2008 (Jul-Aug) -29.0, 2009 -28.7, 2010 -30.4, 2016-2017
   -32.5 and -31.9; `cov(w,q)` the same pattern (5.0-5.8, then 7.2-9.0). One step between 2007 and
   2008, no ramp after it. Winter slope of `cov(w,chi75)` on `w'T'` (ppm/K): 2007/08 -0.52, 2008/09
   -0.28, 2011/12 +0.31, 2015/16-2017/18 +0.59 to +1.44, a gradual change with the sign change
   between 2009 and 2011, not at 2008. Cause not identified.
2. **Rerun of the `IRGA75` chain with the heat scale 0.6 before 2008** (`IRGA75/01` version 3,
   item 25): `01` → `05` → `99` → overview notebooks. **Done 10 Nov 2026**, product of 4 Nov kept
   in `_product_2026-11-04/`. 2004-2006 minus LI-7200 +349 → +125; Nov-Apr days +136 → -4; May-Oct
   days +303 → +222; 2008-2017 within ±17 per year (gap-filling models refitted on all years).
3. **Uncertainty bound T16:** `IRGA75/01` and `05` with the scale 0.4 before 2008, after item 2.
   Scale 1.0 is the product of 4 Nov. **Done 10 Nov 2026** (`TESTS_T16_COMPARISON_2026-11-10`).
   Annual NEE at 1.0 / 0.6 / 0.4: 2004 +248 / -18 / -145, 2005 +275 / +54 / -54, 2006 +457 / +271 /
   +135, 2007 +123 / -41 / -152. 2004-2006 minus LI-7200 at 0.4: +2.
4. **Too-low nights** (about -50 to -70 gC m-2 per year in every period, item 25): set up two or
   three test variants and run them on the new product.
   **Set up 11 Nov 2026**, to run overnight with `run_tests_T17-T19.sh` (about 3 h), comparison in
   `TESTS_T17-T19_COMPARISON_2026-11-11`. All are `IRGA75/05` on the product `01`:
   - T17: the Lloyd-Taylor fill of the wet night gaps (flag 3) raised by its mean difference to the
     LI-7200 in the parallel period (product: -1.46 umol m-2 s-1 on 1,065 night half-hours).
   - T18: every night fill raised by the offset of its flag (XGBoost -1.08 on 175, Lloyd-Taylor -1.46).
   - T19: measured nights below 2 degC with a wet window or an overcast sky removed before
     gap-filling, so the wet-night fill takes them (the cold-night bias of item 11).
   The offsets of T17 and T18 are fitted in sample, so the parallel period closes by construction;
   the tests size the effect on 2004-2015. On the nights both measured the two analysers agree
   (-0.05).
   **Run 11 Nov 2026.** Offsets at CUT_50: Lloyd-Taylor +1.48, XGBoost +1.11. 2004-2006 minus LI-7200:
   product +125, T17 +225, T18 +324, T19 +132; the early gap lies in the May-Oct days. T19 removes
   8 % of the measured nights and leaves the Lloyd-Taylor fill at -0.80. RECO_NT is unchanged by T17
   and T18, so their offset goes into GPP. Not adopted.
   **Diagnosis 12 Nov 2026** (parallel period, CUT_50, scratch scripts): of the -1.46, about 1.1 is
   the model: the dry-night TA model also underestimates the LI-7200 on its wet-window nights (+1.3
   to +2.4 on nights with AGC >= 56.25; rain or overcast alone within ±0.4; TS 0.05 m instead of TA
   removes a quarter). About 0.3 is the fit set: the LI-7500 threshold admits 780 dry nights between
   u* 0.435 and 0.526 that lie 1.18 below the model. Night NEE rises with u* up to the highest bin in
   every period and for both analysers; the LI-7500 nights at 0.435-0.526 lie about 2 below the
   relation at u* >= 0.65 in every period. Both files carry the same u*.
   **Set up 12 Nov 2026**, to run overnight with `run_tests_T20-T23.sh` (about 4.5 h), comparison in
   `TESTS_T20-T23_COMPARISON_2026-11-12`:
   - T20: wet-night model fitted only on dry nights with u* >= 0.5264.
   - T21: T20 and a seasonal wet-window factor on the Lloyd-Taylor fill (LI-7200 measured over its
     own dry-night model on wet-window nights of the parallel period).
   - T22: the LI-7200 USTAR thresholds [0.4155, 0.5264, 0.6472].
   - T23: T22 and the wet-window factor.
   **Run 13-14 Nov 2026.** Wet-window factor at CUT_50: 1.40 May-Oct, 1.29 Nov-Apr (in sample).
   Parallel period, LI-7500 minus LI-7200 night sum (gC m-2): product -290, T20 -244, T21 -141, T22
   -158, T23 -54; Lloyd-Taylor fill on LI-7200-measured nights -1.46 → -1.09 (T20, T22) and 0.01
   (T21, T23). Annual NEE 2004-2015 rises by about 30 (T20), 100 (T21), 55 (T22) and 125 (T23) per
   year; with T23 every year 2004-2015 is a source (+58 to +342). T22 raises RECO_NT by 140-230 and
   GPP_NT by 115-175, close to the LI-7200 in 2016-2017. Decision pending.
4a. **Why the record is near neutral or a source** (15 Nov 2026, scratch `source_diag.py`, against
   FLUXNET CH-Lae v1.3 `NEE_VUT_REF`, `CUT_50`, gC m-2 per year, split by our `DAYTIME`):
   - Day uptake 600-1050 and night release 700-900 nearly cancel in every year.
   - The LI-7200 nights are 797-904 in every year 2016-2025 (mean NEE -23); the LI-7500 nights of this
     product 698-892 in 2004-2015, and 120-180 below the LI-7200 in 2016-2017.
   - FLUXNET nights are 233-467 in 2004-2015 and 661-1020 from 2016, a step of about 2.5 at the change
     of analyser. Against FLUXNET this product is +212 to +647 per year in 2004-2015, almost all at
     night; days within about ±100. In 2016-2024 the two differ by ±50-210 with both signs.
   - The early sources (2005, 2006, 2008, 2009) are weak days (-592 to -664 against about -800),
     also in FLUXNET (-491 to -661) and in the raw covariances; not the nights.
   - USTAR scenario means: LI-7500 CUT_16 / 50 / 84 -66 / +24 / +97, LI-7200 -76 / -23 / +2. Night NEE
     has no u* plateau, so the threshold sets the night total.
   - Storage `SC_SINGLE` sums to about +15 per year for the LI-7500 (2004 +39), -2 for the LI-7200.
   **Radiation-dependent heat scale, 15 Nov 2026:** the QCL comparison of October 2005 does not
   identify one: with all daytime half-hours s = 0.90 - 0.86 SW_IN/500, with |M| < 8 the slope is
   +1.00 ± 0.68; radiation and flux size are confounded (2008 the same). Tests T24 (this s before
   2008) and T25 (before 2016) as sensitivity bounds, `run_tests_T24-T25.sh`, comparison in
   `TESTS_T24-T25_COMPARISON_2026-11-15`. Effective day scale per year 0.31-0.38. Shift of
   FC_L1.1 on corrected half-hours: about -120 per year in 2004-2007 (from 0.6), about -330 in
   2008-2015 (T25, from 1.0). Both T24/T25 05 runs failed twice with a MemoryError in the
   partitioning cell; their notebooks are committed unexecuted, and the comparison ran without them.
   **The radiation scale fails the daytime checks against the closed-path references** (scratch
   `ref_day.py`, `par_day.py`). Per reference, the day scale that removes the mean daytime bias
   is: 2005 QCL-L -0.2 (85 half-hours, se of the bias 0.43 µmol m-2 s-1), 2008 QCL-ISO 1.3 (176,
   se 0.45), LI-7200 2016 and 2017 0.95 each (in-sample). Per SW_IN class, it does not fall to 0 at
   high radiation in any period: it is 0.6 above 500 W m-2 in 2008 and 1.0 in 2016-2017. The radiation
   scale biases the LI-7500 by -2 to -3.5 µmol in 2008 and in 2016-2017 at SW_IN > 300. Only 2005
   supports a low scale, and it does so at every radiation level. T24 and T25 are therefore bounds,
   not candidates.
5. **End date of the heat scale:** decide from items 1 A-C whether the switch stays at 1 Jan 2008.
   **Decided 10 Nov 2026: the switch stays at 1 Jan 2008.** The summer covariances step once between
   2007 and 2008 and the summer wind test gives about 1 from 2008; the gradual winter change of
   2008-2015 is a winter temperature response of unknown cause, not a measure of the daytime heat
   scale, and stays open under item 25.
6. **Uncertainties:** per-year daytime range from the scales 0.4 and 1.0; the May-Oct daytime gap
   of 2004-2006 (about +220 after T15) stated as undetermined.
7. **Docs:** `docs/Issues.md`, `docs/L1.1.md` and `docs/L1.1_Approaches.md` still describe the
   heating factor 0.84 for 2004-2015 as uncorrected; replace with the scale 0.6 before 2008 and its
   evidence. Figures through `workflow/95_DOCS_FIGURES/`. Run `check_no_names.py`. No build unless
   asked. **Done 11 Nov 2026** for `L1.1.md`, `L1.1_Approaches.md`, `Issues.md`, the version pages
   and `IRGA75_Comparisons.md`. The notebooks that test the size of opco (`FLUX_NEE_IRGA75_EVALUATION`,
   `OPCO_TRANSFER_CHECK_2004-2017` version 2) rebuild it at scale 1 from `BIAS_HEAT_DAY_OPCO`; the
   monthly opco climatology of `FLUX_NEE_IRGA75_COMPARISONS` and `EVALUATION` is split at 2008. All
   rerun 11 Nov, prose updated. At scale 1 the winter test now gives 0.64 +- 0.32 for 2004/05-2006/07
   (wind test 0.22), so both LI-7500 tests support a smaller heating effect before 2008. Still open:
   the climate-baseline table in `Issues.md` was computed at full size and has no notebook.

**Next steps (2 Nov 2026, evening), in order.** Scope of the current processing decided: the storage screen of
the `IRGA75` (item 20) and one USTAR set per analyser (item 18, changed 3 Nov 2026); opco unchanged; the
remaining `IRGA75` biases stated as uncertainties, not corrected (item 21).

**Item 21 against item 22, by day:** the self-heating estimate from the LI-7500 data alone (3 Nov
2026, phase 4, below) finds no step at 2007/2008 and an over-correction of opco's heat part of about
15 % before 2016 (s_day 0.84), about -80 to -150 gC m-2 per year. This argues against the day fix of
item 22 (the correction of Etzold et al. 2011 instead of opco by day before 19 Dec 2007), which
rests on a step at that date; recommended not to adopt it and to state the daytime bias as an
uncertainty (step 3). The wet-night fill of item 22 is tested in the next block.

**Next: gap-filling of the `IRGA75` wet nights** (3 Nov 2026; decides `IRGA75/05` before the rerun).
In 2016-2017 the XGBoost fill of the LI-7500's humid night gaps is 1.48 umol m-2 s-1 where the
LI-7200 measured 4.83 in the same half-hours (item 22). XGBoost learns from the few humid nights the
LI-7500 measured, which read low (item 19) and are not representative (rain nights cannot be
measured). The wet-night fill is gap-filling only: no measured value changes. Test in this order:
- Remove the biased humid LI-7500 nights from the data and from the XGBoost training (the
  quality-control step of item 19), fill with XGBoost as before, and compare its fill of the wet
  night gaps with the LI-7200 on the same half-hours in 2016-2017.
- If it comes close to the LI-7200 (4.8 umol m-2 s-1), keep XGBoost as the only gap-filling method.
- If it stays low, which is expected in part because few wet-condition examples remain, fill the
  LI-7500's wet night gaps (rain in the previous 3 h or RH >= 99.5 %) with Lloyd-Taylor fitted on its
  own dry nights (3.62 in the overlap), as a special case with its own gap-filling flag value.
- Either way, report the XGBoost, Lloyd-Taylor and donor fills side by side as a sensitivity, and
  state that the fill is still about 1.2 umol m-2 s-1 low in the overlap.
- **Include the cold-night findings of item 11 (3 Nov 2026)** in the same test: 89 % of the
  cold-night deficit (about -53 gC m-2 per year in 2004-2015) is in gap-filled overcast nights.
  Test a cloud feature for XGBoost (cloudiness from LW_IN and TA; LW_IN is missing in 2004 and
  changed sensor in 2016), the wet-window screen (AGC >= 56.25), and a night term in opco on
  cloudiness. Use no RH thresholds across 2016 (the RH sensor change makes them select different
  nights); define "humid" or "wet" by rain, cloudiness or AGC instead, also in the steps above.
- **Tested 3-4 Nov 2026** (`research/reports/wetnight_2026-11-03/`, scratch replica of `IRGA75/05`,
  `CUT_50` 0.4294, storage screen on; overlap night gaps where the LI-7200 measured, n 1246, LI-7200
  4.95 umol m-2 s-1; on the nights both measured the two agree, 4.60 against 4.62):
  - XGBoost as in `05` 2.58; with the wet night records (rain 3 h, AGC >= 56.25) removed from data
    and training 2.41; with a cloudiness feature 2.35; both 2.14. Neither helps: the low fill is not
    learnt from biased wet records.
  - Without VPD 3.24: VPD near 0 in rain and fog gaps maps them to the LI-7500's low calm foggy
    nights. Dropping VPD also changes the days (about +40 gC m-2 per year), so not for the whole model.
  - Lloyd-Taylor on the LI-7500's own dry nights (no rain 3 h, no wet window), for the night gaps
    with rain, a wet window or an overcast sky (CI >= 0.8): 3.37, the best LI-7500-only fill; for
    all night gaps it makes the dry clear gaps worse. Effect: night 2004-2015 about +95 gC m-2 per
    year, annual NEE +82 (2004-2009) and +108 (2010-2015).
  - About 1.6 umol m-2 s-1 remains in every LI-7500-only fill: the nights it misses respire more than
    its temperature response predicts. Only the LI-7200 donor model gets closer (4.33, report C).
  - Recommended, not decided: the Lloyd-Taylor fill for the wet or overcast night gaps, with its own
    flag value, XGBoost with VPD for the rest; XGBoost, Lloyd-Taylor and donor side by side as a
    sensitivity; the remaining 1.6 stated as an uncertainty towards less uptake.
  - **Built 4 Nov 2026:** diive `run_level41_xgb_wetnight` / `LongTermGapFillingXGBoostWetNightTS`
    (issue #445, v0.93.0; merged into `indev` 4 Nov 2026, not pushed), columns `_gfXGWN`, flag 3.
    Set in `IRGA75/05` next to the plain XGBoost fill (Settings `RUN_WETNIGHT`, `WETNIGHT_*`;
    Step 7), not run. Partitioning, the annual sums of the merge
    and `99` still use `_gfXG`: decide which fill the product uses.
- **Once decided: a docs page of its own on this gap-filling** (requested 3 Nov 2026), nested under
  `L4.1.md` in the sidebar and the PDF chapters, like `L3.3_Constraints.md` under `L3.3.md`: why the
  LI-7500 wet nights need it, the method chosen, the validation against the LI-7200, the flag value
  and the sensitivity.
Recommended, not decided: the day fix of item 22 stays a sensitivity test, not a correction; keep opco by day and state the
daytime bias of 2004-2007 (possibly to 2009) as an uncertainty, until an internal, year-by-year
heating estimate (report option 5) or the QCL periods (item 17) can test it.

**Next: estimate the self-heating of the LI-7500 from its own data** (3 Nov 2026; to be investigated
in detail over several sessions; report option 5). Aim: a year-by-year heating factor for the
daytime opco correction, from the open-path data and standard meteorology alone, without a
literature factor or a hand-set break, and usable for any long open-path record. Level-1 output is
enough to start; the raw data are needed only for a spectral approach later. Three independent
estimates:
- **A. Frozen winter days.** On frozen days (TA below about -2 degC) the true daytime flux is close
  to respiration, so apparent uptake beyond the respiration of the LI-7500's own nights at the same
  temperature is heating; fit a factor per winter. Signal already seen: opco leaves 2.6-5.5
  umol m-2 s-1 on such days in 2005-2013, the LI-7200 0.6-1.5. Risk: winter photosynthesis of the
  conifers on sunny days; strict selection needed.
- **B. Wind contrast in the growing season.** Fit a light-response model per period and regress
  the remaining daytime flux on the shape of the expected heating term (radiation, temperature,
  wind); the existing wind test of `OPCO_TRANSFER_CHECK` made into an estimator. Pool years, or
  winter and summer, against the noise (about +-0.6 per year). Risk: wind also changes the true
  flux (canopy coupling, advection).
- **C. Mean CO2 density against the profile system.** Warmer air in the path lowers the density the
  LI-7500 reads by about 0.3 % per K; a residual against the LI-7000 profile at the top of the tower
  that follows sun and wind, after removing the slow calibration offset, measures the path warming
  in kelvin. Risk: the analyser's temperature dependence and zero drift.
- **Check:** fit on the LI-7500 alone, including 2016-2017; in the overlap the corrected LI-7500
  must match the LI-7200 on the same half-hours. A and B should give consistent factors per year,
  and C the size of the warming.
- **First:** handle the calibration offsets of 2004-2007, which scale every density-dependent term;
  the fieldbook gives dated checks on 26 Sep 2007 (zero +31 ppm, previous zero 7 Feb 2006, H2O span
  coefficient 0.9364 to 1.2032) and 19 Dec 2007 (zero -46.6 ppm). In GIN these sit in the bulk
  entry dated 3 Jun 2011, which holds all entries of 2006 to mid-2011.
- **Start:** A and B as scratch work with a short report, then C if the profile data hold up.
- **First run, 3 Nov 2026** (`research/reports/selfheating_2026-11-03/`, phases 1-3 and an independent
  review; no LI-7000 profile data exist, so C used other references). CO2 scale: -6 ppm 2004-2005,
  -21 ppm Feb 2006 - Sep 2007, -44 ppm 26 Sep - 19 Dec 2007 (+11 to +55 gC m-2 per year). H2O span
  gain stepped at the calibrations, +30 % in May 2008 - Dec 2010 (FC -0.5 umol m-2 s-1 at summer
  midday, -27 to -38 gC m-2 per year; supported by the energy balance). A (frozen days) about 0.53,
  B (wind contrast) 0.48 after subtracting a failed placebo of 0.42, C no independent estimate.
  Review verdict: opco's heat part over-corrects before 2016 (robust; no step at 2007/2008), but
  the level is about 0.6 +- 0.15, not 0.51 +- 0.12; one factor day and night is not supported
  (overlap nights need about 0.08); the change in annual NEE 2004-2015 is about -200 to -330 gC m-2
  per year (1 sd 120 or more), not -333 +- 80; a non-heating analyser difference of 160-440 gC m-2
  per year in the overlap is as large as the step between the eras. The same head (75H-0640) is
  recorded in Dec 2010 and 2016-2017. Next, ranked: (1) the LI-7200 data of Dec 2010 - Jun 2011
  (fieldbook: calibrated 16 Dec 2010, serviced 3 May 2011, data downloaded from its memory stick on
  3 May and 30 Jun 2011), the only out-of-sample test before 2016; **found 13 Dec 2026**, see
  item 26; (2) retrain opco with part of 2016-2017 held out and run A and B
  there; (3) separate day and night factors; (4) B with the anchored difference instead of the
  placebo subtraction; (5) split the overlap difference into wet records, selection, USTAR and
  gap-filling; (6) s by hour or season; (7) raw-data reprocessing.
- **Second run, 3 Nov 2026 (phase 4, LI-7500 data only).**
  - Refined A (`phase4_A_refined/`): day and night separated, no night heat term, frozen-night
    respiration from u* >= 0.6 and modelled on TA without the cold-night decline. **s_day = 0.84
    for 2004-2015** (systematic 0.79-0.88, 16-84 % 0.69-0.99), 2004-2007 0.76, 2008-2015 0.89, no
    early-late contrast. The 0.53 of phase 3 came from the respiration reference: frozen LI-7500
    nights before 2016 are biased low (negative below u* 0.6; slope 0.63 per K against 0.06 for
    the LI-7200, see item 11). opco therefore over-corrects frozen days by about 15 %, not by half;
    a TA-binned reference (0.63) is the lower bound if the cold-night decline were real. The
    overlap recovers the LI-7200 value within 0.1 on relaxed winter selections. No two-term shape
    fits better.
  - Thermal signals (`phase4_thermal/`): negative. `TA_EP` is the LI-7500 thermistor (EddyPro
    `col_air_t=13` in every run, also used for the LI-7200 runs), 1.9-2.1 K above air at night; the
    cooler voltage follows it. Neither explains the LI-7500 minus LI-7200 difference beyond the
    meteorology in season-held-out tests. The bias grows with cold while the head excess shrinks
    (per K of excess about 10 times larger below 0 degC than above 20 degC), which argues for a
    calibration temperature sensitivity (Deventer et al. 2021) or unseen surfaces rather than
    classic self-heating. The signals show no lower heating before 2016.
  - Consequence: the daytime over-correction before 2016 is about 15 % of opco's heat part, about
    -80 to -150 gC m-2 per year in annual NEE (scaling of the phase 3 sensitivity; not rerun), far
    less than the first run suggested. The larger open problems are the LI-7500 night biases (cold
    nights, wet records), not the daytime heating.
- **Third run, 4 Nov 2026 (phase 5, `phase5_holdout/`; ranked item 2, A only).** opco refitted with
  whole blocks of 2016-2017 held out (a year, a winter, alternating months). Out of sample its own heat
  part no longer matches the LI-7200 on cold days: the matching factor is 0.31-1.08 on the 6 frozen
  days and 0.62-1.12 on the 29 days of Nov-Mar below 0 degC. The refined estimator follows it: within
  about 0.1 on 29-64 days, and 0.2-0.5 high on the 6 frozen days (inside the bootstrap range). The
  method is not biased low, so the 0.84 is not a method artefact. Any bias would put the true factor
  lower, not higher. The cold-night reference choice (0.84 against 0.63) cannot be tested in the
  overlap. One winter alone gives errors up to +-0.9, so per-year values from A are not usable.
  Season: out of sample, opco's factor differs by season by up to 0.15-0.25 (DJF 0.84-0.93, JJA
  0.98-1.00); in 2004-2015 the adjusted factor stays at 0.68-0.87 from November to April. A cannot
  measure summer. Frozen days carry 6 % of the daytime heat part, so the annual -80 to -150 gC m-2
  rests on a transfer that is uncertain by about as much again. H as regressor (sonic H, within
  light x temperature cells): no usable factor. At fixed light opco's heat shape barely varies
  with H, and an extra H slope remains even in sample. In May-Sep 2004-2015 the LI-7500 shows no H
  slope beyond that of the overlap. The higher `k_op` share of 2013-2015 (36-49 % of daytime
  half-hours, against 4-23 % before) does not show in the H slope.
- **Calibration errors, 4 Nov 2026** (`research/reports/calibration_2026-11-04/REPORT.md`): ready to
  adopt for the documented segments (fieldbook dates and check readings): CO2 read 20.9 ppm low with
  span slope 0.9966 (7 Feb 2006 - 26 Sep 2007), 44.2 ppm and 1.0090 (to 19 Dec 2007), -1.8 ppm and
  1.0037 (to 16 May 2008); H2O span gain 1.115, 1.023 and 1.302 (26 Sep 2007 - 16 Dec 2010). Annual
  NEE +38 (2006), +48 (2007), -27, -36, -38 (2008-2010), with opco re-applied +67, +83, -29 to -40;
  mainly by day. The energy balance of May 2008 - Dec 2010 goes from 1.095 to 0.952; zero in the
  overlap. Undocumented segments left uncorrected (about +-12 gC m-2 per year). To do: a pre-step in
  `IRGA75/01` before opco (FC, FH2O, LE, H, CO2 density), using the calibration function being added
  to opco; opco re-evaluated, not refitted.
- **Calibration temperature sensitivity, 4 Nov 2026** (`research/reports/caltemp_2026-11-04/REPORT.md`):
  no basis for a correction. The literature term (S w'T', Deventer et al. 2021) fits at the expected
  size but explains nothing held out; the cold bias sits where w'T' is about 0 (overcast, calm), and
  opco's k term already covers the effect.

1. **Smaller fixes, before the rerun,** so that one rerun covers everything.
   - **Done 4 Nov 2026 (set, not run):**
     - `IRGA72` low sample flow of December 2022 in `REMOVE_DATES` of `IRGA72/05` and `25`, from the
       logged flow: intermittent from 2022-12-05 17:15, mostly 0 to 3 l min-1 from 8 to 19 December,
       normal again from 2022-12-20 12:00.
     - The boom removal of 20-26 Dec 2018 (so far only `H` in `IRGA72/35`) also in `IRGA72/05` and `25`.
     - Both mirrored in the detection notebook; its settings match `05` (checked).
     - The gap-filling settings were already identical in all six chain notebooks (XGBoost, features,
       feature engineering, MDS, L4.1 call); nothing to change.
     - Docs updated 4 Nov 2026: `Issues.md` (December 2022 section, now 5-20 Dec), `Version_FP2026.1.md`
       (December 2022, and its `LE` of 23 Jan - 29 Feb 2016 is unreliable), `Yearly_Notes.md` (2022 section;
       2016 `LE` removal). Docs after the run: `L3.2.md` table (new rows).
   - **Set 4 Nov 2026:** the AGC window of the LI-7500 at Level 2 is 40-65 instead of 40-90 (`IRGA75/05`,
     `25` and the detection notebook): from an AGC of 68.75 the flux is biased against the LI-7200 in
     2016-2017 (by day median -3 to -5 umol m-2 s-1 from 62.5); it removes 0.2-2.3 % of the kept records
     per year. `docs/L2.md` still says 40-90; update it after the run. Not run yet.
   - **Checked 4 Nov 2026 (item 24):** the `IRGA72` `LE` between the removed start-up periods,
     23 Jan - 29 Feb 2016, does not follow the LI-7500 (slope 0.04, r 0.17, means 12 against 29 W m-2
     on 947 paired records; from late May the two agree, r 0.55-0.70). Removed from `LE` in
     `IRGA72/25` (`['2016-01-23', '2016-02-29']`, not run). FP2026.1 as released contains these
     values: note it on `docs/Version_FP2026.1.md` and `docs/Issues.md`.
   - **Product fill of the LI-7500 years: `_gfXGWN` (decided 4 Nov 2026; set, not run).** `IRGA75/05`
     has `PRODUCT_FILL = 'xgbwn'` (if `RUN_WETNIGHT`), and its nighttime and daytime partitioning use
     it. The stage merge `99_FPPC_MERGED` copies the LI-7500 `_gfXGWN` NEE values and flags (CUT_16,
     CUT_50, CUT_84) into the product columns `_gfXG` for 2004-2015 (`LI7500_FILL`, `REPLACED`); flag
     3 marks the Lloyd-Taylor values; its value check compares those columns with their source. The
     LI-7200 years keep plain XGBoost. **It must be stated clearly wherever `_gfXG` is described**
     that the product's NEE `_gfXG` holds the wet-night fill for 2004-2015 (flag 3). Done: the About
     of `99_FPPC_MERGED`, and `80_FINALIZE/variable_info.py`, whose descriptions of the NEE `_gfXG`
     columns and their flags in the merged product (any file with `FLAG_FLUX_SOURCE`) now say so, also
     in the generated `_INFO.md`. After the run: `docs/Variables.md` (the `_gfXG` row, the flag row,
     and the `gfXG` entry of the naming table), `L4.1.md`, `Current_Processing.md`
     and the new gap-filling page.
   - **opco options in `IRGA75/01` (set and run 4 Nov 2026, `64f94b5`):** calibration pre-correction of the
     documented segments 2006-2010 (opco `correct_calibration`, no value lost), xi for day and night, and the
     per-half-hour uncertainty `BIAS_UNC_OPCO` (coverage 0.68). A/B test of day/night xi in a replica of the
     chain with partitioning (`research/reports/xidn_2026-11-04/REPORT.md`): NEE changes by no more than the
     gap-filling noise (+-20 gC m-2 per year); in 2017 RECO and GPP are closer to the LI-7200 (RECO_NT -405
     against -499 gC m-2); kept. Decided 4 Nov 2026: the night tests of `IRGA75/05` and the detection notebook
     keep the constant `OPCO_SIGMA` = 1. `BIAS_UNC_OPCO` at night is 0.35-0.5 umol m-2 s-1 in April-October
     and 1.4-1.8 in November-February (median 0.65); in winter it would let more nights of apparent uptake
     pass, and it already contains the random noise of both analysers, which `FS`/`PAS20` count again.
     `BIAS_UNC_OPCO` goes into the uncertainty of the product and of the annual sums instead.
2. **Rerun once, with the decided settings** (both are set, nothing else is to change).
   - **Done 4 Nov 2026, not committed:** detection notebook (declared sets confirmed within
     0.005 m s-1), `05`/`25` of both analysers, `IRGA75/35`, both `99`, `99_FPPC_MERGED`,
     `80_FINALIZE/10`, the detection notebook again and all ten `90_OVERVIEW/FLUX_*`, without errors.
     Fixes made on the way: the value check of `99_FPPC_MERGED` no longer compares dtypes; the
     overviews accept fill flag 3; `FLUX_NEE_IRGA75_INDEPENDENT_ESTIMATES` and `_PARTITIONING_COMPARISON`
     read the LI-7500 `_gfXGWN` under the `_gfXG` names (the fill that `IRGA75/05` partitions);
     `FLUX_GPP` allows the 7 night half-hours without `GPP_DT_OF_CUT_84` in May 2007 (0/0 in float32
     in diive's port of ONEFlux `gpp_vpd`, as in ONEFlux; diive issue holukas/diive#446, v0.93.0).
     The prose of the detection notebook and the overviews was checked against the outputs and
     updated; captions written by code cells show the new text only after the next run.
   - **Open points from the run (next session):**
     - **Done 6 Nov 2026 (not committed):** the parallel section of `FLUX_NEE`,
       `FLUX_NEE_IRGA75_COMPARISONS` and `_EVALUATION` read the product fill `_gfXGWN` for the
       LI-7500 (`FLUX_NEE` keeps plain XGBoost beside it); `FLUX_GPP`, `FLUX_NEE` and `_COMPARISONS`
       leave the partial daytime year 2005 out of all statistics. All rerun, text updated. Results:
       the early LI-7500 years lie further from the LI-7200 years (2004-2006 +349 instead of +268
       gC m-2 per year, 2004-2011 all net sources, 2010-2015 at the LI-7200 level); the gap is now
       almost entirely by day, since the filled winter nights no longer sit below the measured ones.
       Against Etzold et al. (2011), 2005-2009: opco about 640 apart, the Burba-type correction about
       190, no self-heating correction about 25; the biometric sink of 2006-2009 is reached only
       without a correction. This bears on the daytime revisit of step 3. In the parallel period the
       LI-7500 shows 407 gC m-2 more uptake than the LI-7200 with the product fill (528 with XGBoost
       alone). The detection notebook section 7 (FLUXNET) still reads plain `_gfXG`; left as it is.
     - Test run `T2` has no wet-night fill, so its comparison in `_INDEPENDENT_ESTIMATES` overstates
       the effect of the relaxed tests. Rerunning it does not help: the relaxed negative-night tests it
       was made for are part of `05` since 30 Oct 2026, so `T2` is an outdated copy of `05` for
       2004-2006, not a test of anything still open. Drop its comparison from `_INDEPENDENT_ESTIMATES`.
     - **Overnight tests T4-T12 (set up 6 Nov 2026):** `run_tests_T4-T12.sh` in
       `30_FLUX_POST-PROCESSING_CHAIN` runs them in order (logs in the data folder,
       `_logs_T4-T12/`), and `TESTS_T4-T12_COMPARISON_2026-11-06.ipynb` compares them with the product
       run. T4-T6: `IRGA75/01` and `05` with the daytime heating part of opco scaled by 0.84, 0.5 and 0
       (opco `predict(heat_scale=...)`; the daytime revisit of step 3). T7-T8 and T9-T10: `IRGA75/05` and
       `IRGA72/05` with random seeds 1 and 2; T11-T12: `IRGA75/05` with 50 and 200 trees (item 8). Each
       writes its own output file. `T4_01` was checked: daytime heating part 0.84 of the product's,
       night and H part unchanged.
       **Run 6 Nov 2026, all twelve without error; results** (gC m-2 per year, `CUT_50`, product fill):
       - Heat sweep (scale 1 / 0.84 / 0.5 / 0): 2004-2006 minus LI-7200 +349 / +251 / +61 / -231;
         2010-2015 minus LI-7200 +15 / -72 / -258 / -556; 2005-2009 minus Etzold et al. (2011)
         +633 / +548 / +373 / +97; parallel period, half-hours measured by both, LI-7500 minus
         LI-7200 -5 / -48 / -133 / -263 gC m-2. No single scale fits all periods: scale 1 already
         agrees with the LI-7200 in 2016-2017, so the excess of 2004-2006 is not explained by the
         daytime heating part alone but by something that changes over time. The night stays 70 to
         115 below the LI-7200 at every scale. Input to step 3.
       - Seeds: `IRGA75` annual SD 1 to 6, period means within 3; `IRGA72` annual SD 3 to 12, except
         2016 (SD 26, 48 to 98) and 2021 (10); 2016-2025 mean within 5. The model noise is small.
       - Trees (item 8): 50 trees give 20 to 80 less than the 80 chosen by cross-validation, 200 trees
         up to about 40 more (2017: -97 / -15 / +23). About ten times the seed noise, the same order
         as XGBoost minus MDS.
       - CUT order: 2006 (`IRGA75`) and 2017 (`IRGA72`) lie outside `CUT_16`-`CUT_84` in every seed and
         tree run; scale 0 adds 2004, scale 0.5 has none. The unordered scenarios are structural, not
         model noise.
     - **`CUT_50` outside `CUT_16`-`CUT_84` (investigated 6 Nov 2026, scratch):** not a defect. Each
       scenario is gap-filled by its own models, and the threshold also removes daytime records
       (`run_level33_constant_ustar` with its default `nighttime_only=False`), which moves the sum the
       other way than the night records. The annual sum therefore need not rise with the threshold:
       with `_gfXGWN` only 2006 lies outside (457 against 313 to 438), with plain `_gfXG` 2005 and 2006,
       LI-7200 2017; MDS shows the same pattern (r 0.86), so it lies in the data more than in the
       models. To decide: (1) a note on L3.3 or the uncertainty page that the scenario sums are not
       ordered; (2) decided 6 Nov 2026: the USTAR filter keeps applying by day and by night
       (`nighttime_only=False`), as in ONEFlux; `docs/L3.3.md` ("By day as well") already says so; (3) whether the USTAR uncertainty should use the largest
       distance from `CUT_50` instead of half the `CUT_16`-`CUT_84` spread (Pastorello et al. 2020 use
       the latter). Not recommended: one `CUT_50` model for all scenarios.
     - `FLUX_NEE` gives the mean annual `NEE` as +107 (2004-2015) and -23 (2016-2025) gC m-2 per year;
       `docs/Issues.md` (about line 228) still quotes -82 and -18. Update in step 4.
     - Wording not yet decided: the `FLUX_RECO` callout ("most of all in winter", "fewer and
       lower nights"; the outputs show neither, proposed: "at a given temperature the gap is
       largest below 0 degC", "drier and lower nights"); the unsourced "140 to 360 gC m-2" in
       `FLUX_NEE_IRGA72_WET_NIGHTS` cell 1 (the current files give about 200 to 440 with the
       nighttime partitioning); the windy-winter years in
       detection notebook cell 116 (2018 not supported).
   - `IRGA75/01` is already run (4 Nov 2026); start with the USTAR detection notebook.
   - The USTAR detection notebook first. It was switched on 3 Nov 2026 to one set per analyser
     (item 18) and not run since; its check in section 2 and the new table in section 11 must
     confirm the declared sets.
   - `05` and `25` of both analysers, `IRGA75/35`.
   - Then both `99`, the stage merge and `80_FINALIZE/10`.
   - Then the detection notebook a second time, so that its comparisons with the chain show the
     new run and its check of Level 3.2 against `05` passes. Update the text of its sections 6, 7,
     9, 10 and the calm-hours table of section 11, and Main findings.
   - Then the `90_OVERVIEW` notebooks. `FLUX_NEE_IRGA75_COMPARISONS` and `_EVALUATION` and the
     test notebooks `T1`-`T3` declare the per-analyser sets; after the run, update the threshold text of
     the two overview notebooks (0.44, 0.52).
   - The scratch estimate of 2 Nov 2026 (`IRGA75` 2004-2015 about +7 gC m-2 per year, `IRGA72`
     2016-2025 about -38, overlap gap about -250) used the merged USTAR set and no longer applies;
     the run gives the numbers.
3. **State the remaining `IRGA75` biases as uncertainties, per year** (item 21), in
   `docs/Issues.md` and on the version page, as a table; no sensitivity column.
   - Day, 2004-2015: possibly too little uptake, about -80 to -150 gC m-2 per year, from an
     over-correction of opco's heat part by about 15 % (s_day 0.84, phase 4 of the self-heating
     estimate); no step at 2007/2008. **Revisit once the run has new outputs** (agreed 4 Nov 2026):
     compute the daytime bias with the chain instead of the scaling (heat_scale 0.84 as a
     sensitivity run of `IRGA75/01` and `05`), and set it against the climate baseline, which
     showed about +230 for 2004-2009 before the calibration pre-correction. The earlier 0 to -230 for 2004-2009 (climate baseline and
     wind test) is superseded. **Sensitivity run done 6 Nov 2026 (T4-T6, results under step 2):**
     scale 0.84 lowers the annual sums by about 80 to 110 in every year; it closes the 2010-2015 gap
     to the LI-7200 by day but widens the parallel-period gap, so a single scale is not supported.
     To decide: whether the daytime uncertainty is stated as the 0.84 shift (about -80 to -110) or
     as the span to scale 0.5. The investigation of 7 Nov 2026 (item 25) places most of the
     remaining gap in the raw CO2 covariance before 2008, not in opco.
   - Night, 2004-2017: possibly too little respiration, 0 to +200 gC m-2 per year, from the rain
     gaps the LI-7500 does not measure. Of this, the cold (below 2 degC) overcast and wet-window
     nights account for about +53 gC m-2 per year in 2004-2015 (item 11), unless the wet-night step
     above corrects them.
   - The two act in opposite directions and partly cancel.
4. **Bring the docs in line with the run.**
   - Passages of 3 Nov 2026 overtaken by the decisions of 4 Nov (checked 4 Nov 2026):
     - `docs/Issues.md` "Calibration of the LI-7500 in 2004-2010" and its bullet in `L1.1.md` and
       `Current_Processing.md`: **partly done (18 Dec 2026).** They now state that `IRGA75/01`
       corrects both errors from 7 Feb 2006 and not the 6 ppm of 2004-2005, with the `FC` changes
       of the notebook. Still to do: replace the phase-1 closure numbers (1.10 to 0.93) with those of
       `calibration_2026-11-04/REPORT.md` (1.095 to 0.952).
     - `docs/Issues.md` cold-night section: its closing "under test" sentence names a cloud term,
       a cloud driver and a wet-window screen. Replace with what the run applies: xi for day and
       night, the AGC window 40-65, and the Lloyd-Taylor wet-night fill (flag 3).
     - `docs/Current_Processing.md` "Prepared for the next run" lists two changes. Fold in the rest
       set on 4 Nov (calibration pre-correction, xi for day and night, `BIAS_UNC_OPCO`, wet-night
       fill, AGC window, the new LI-7200 removals), or move them to "What changed" once run.
     - `docs/L1.1.md` describes the opco run before the new options; `IRGA75/01` was rerun on
       4 Nov 2026, so check its result table and text against the notebook.
   - `docs/L3.1.md` (storage screen), `docs/L3.3.md` and `L3.3_Constraints.md` (one set per
     analyser, the step after 2017, detection notebook section 12), the version pages
     (`Current_Processing`: the sets and results of the run),
     `docs/IRGA75_Comparisons.md` and the annual sums.
   - Replace the unverified "100 to 200" in `docs/Issues.md`, and its 436 / 370 gC m-2 for
     2016 / 2017 and "fills these gaps with too much uptake", which predate the wet-night fill.
   - `docs/L2.md`: the AGC window of the LI-7500 is 40-65, not 40-90.
   - Docs plots without a notebook (rule of 6 Nov 2026: every plot in the docs is drawn by a
     notebook in `workflow/95_DOCS_FIGURES/`). No code for these exists in the repo or the data
     folder; rebuild each in a notebook and link it from its caption:
     - `CH-LAE_2016_IRGA72_low_flow_Feb2016.png`, `CH-LAE_2021_IRGA72_low_flow_May2021.png`,
       `CH-LAE_2023_IRGA72_low_flow_Aug2023.png` (`Yearly_Notes.md`): FC, LE and H,
       SW_IN, the LI-7200 sample flow and the cell CO2 around each removal.
     - `USTAR_thresholds_from_FLUXNET_NEE_VUT_2004-2023.png` (`Issues.md`): `NEE_VUT_USTAR50` and
       `NEE_VUT_REF` per year from the FLUXNET release (made in a spreadsheet).
     - `CH-LAE_2016-2024_phase_shift_fft_SWINvsSWINPOT.png` (`Issues.md`): daily phase shift of
       `SW_IN` against `SW_IN_POT` (FFT), 2016-2024.
   - Storage drift of the LI-7500 (`docs/L3.1.md` "Drift of the LI-7500 storage term" and its Known
     limitations, `docs/Issues.md` "The storage term of the LI-7500 drifts", `Overview.md`,
     `Current_Processing.md`, `IRGA75_Comparisons.md`): the concentration screen was applied in the
     run of 4 Nov 2026. Replace "set for the next run" and the test-run numbers with the storage
     sums and the `NEE` change of the run. Keep the mechanism (the concentration rises in the gaps
     of the wet periods, the rise is never counted, the decline after the gap enters as a negative
     storage flux), and add a figure of it.
   - Fix the inconsistencies found by the docs agents on 2 Nov 2026 (the names in the
     acknowledgments of `docs/index.md` are fine and stay, decided 4 Nov 2026): the end of the 2016
     removal (25 or 26 May), the uncertainty wording of `Current_Processing`, the end date of the
     LI-7500, and the conflicting values in `Yearly_Notes` (2013 clock shift, 2013/2014 fog,
     2018 obstruction dates).
   - Move the scratch findings of 1-2 Nov 2026 (overlap split, climate baseline, concentration
     check, screen tests; research reports `fppc_insights_2026-11-01`) into a notebook, for
     example an overlap notebook in `90_OVERVIEW`, so that the docs can link to the evidence.
   - Add the search for a dated cause of the daytime excess (report H) to section 5 of
     `IRGA75/OPCO_TRANSFER_CHECK` at its next run.
   - Close items 9, 12, 19 and 20.
5. **Later, outside the current work:** moved to `ROADMAP.md` (10 Nov 2026).

**Runs done (30 Oct 2026).** With the relaxed night tests: `IRGA72/05`, `99`; `IRGA75/05`,
`25`, `35`, `99`; `30_.../99_FPPC_MERGED`; `80_FINALIZE/10` (not `20`: FP2026.1 stays as
released); `90_OVERVIEW/FLUX_NEE`, `METEO_VPD`; the comparison and investigation notebooks of
item 12. Next was a release notebook for 2004-2026.09 in `80_FINALIZE`; dropped with the release on
18 Dec 2026.

**Re-run done (31 Oct 2026): the low sample flow of the LI-7200.** `IRGA72/05`, `25`,
`IRGA72/99`, `30_.../99_FPPC_MERGED`, `80_FINALIZE/10` and the overviews were run; no measured
`NEE` or `LE` is left in the removed windows. Against FP2026.1, annual `NEE` 2016-2025 differs by
-21 to +13 gC m-2, 2021 by -101 (`ET` -6 to +12 mm, 2021 +41; after the May 2018 removal;
between two runs without a change in 2016 its NEE moved by about 20, from retraining the models). The note below is kept for the record.
Was: **To re-run: the low sample flow of the LI-7200** (found 30 Oct 2026 in the new overview
notebooks `90_OVERVIEW/FLUX_GPP`, `FLUX_RECO`, `FLUX_ET`, `FLUX_H`, then searched for in the
logged flow rate). `FC` and `LE` were near zero from 28 April to 27 May 2021, in six periods in
February 2016, on 26 May 2016 until 07:45, and from 11 to 14 August 2023. All are now in
`REMOVE_DATES` of `IRGA72/05` and `25` (`docs/Yearly_Notes.md`, 2016, 2021, 2023). Re-run
`IRGA72/05` and `25`, then `IRGA72/99`, `30_.../99_FPPC_MERGED`, `80_FINALIZE/10` and the overview
notebooks. FP2026.1 as released still contains these values. **May 2018 checked (31 Oct 2026):**
the flow fell to zero on 17 May 07:15-16:45 and from 18 May 07:45; `FC` and `LE` of 2018-05-17
07:15-16:45 and 2018-05-18 07:45 to 2018-05-19 11:45 are now in `REMOVE_DATES` of `IRGA72/05` and
`25`. The low `LE` of 13-16 May is weather (normal flow, little radiation) and is kept.

Then, before the release: **the positive early `IRGA75` years** (item 12). Evaluated 30-31 Oct
2026 (`90_OVERVIEW/FLUX_NEE_IRGA75_EVALUATION`): no fault found, opco kept, the difference to
FLUXNET explained. The low gap-filled winter nights are explained by humidity (item 12). Still
open from it: the QCL check (item 17).

**To check (from the docs review of 30 Oct 2026):**

- **opco link**: removed from `docs/Software.md` and `docs/Links.md` because
  `github.com/holukas/opco` returns 404. Re-add it when the repository is public.
- **Photographer's name** in the 2019 photo credit (`docs/Yearly_Notes.md` and the title page).
  `check_no_names.py` does not flag it. Decide whether it stays.
- **Humidity numbers** on `docs/L1.1.md`, `docs/L3.2.md` and `docs/Issues.md` were recomputed
  with the definition 2016-2017, below 5 °C, RH at least 99.5 %. Confirm this is the intended
  comparison.
- **Unverified statement** in `docs/Issues.md`: a correction calibrated in 2016-2017 "would add
  100 to 200 gC m-2 per year". No notebook supports it; check or remove.
- ~~**Release notebook for 2004-2026.09** in `80_FINALIZE`~~: dropped on 18 Dec 2026, together
  with the release (section 1).

In order. Each item is blocked by the one above it, except that the flux items
2 to 4 do not depend on the meteo item 1: their biomet input,
`EDDYPRO_BIOMET_CH-LAE_2004-2026.09.csv`, is written.

1. **Extend the rest of the meteo stage**: `08` to `13` (`99` already merges
   them as they are, to December 2025, since 27 Oct 2026; extending one means
   changing its stem in the `99` registry), `RADIATION_SENSOR_CONTINUITY`, `TA_HOMOGENIZATION_OPTIONS`, the
   `90_OVERVIEW` notebooks and `build_meteo_dashboard.py`; then the
   `docs/Meteo_Data_*.md` pages and dashboards of those variables, including
   the `VPD` page for the two columns of `07`. The `05`
   seasonal-cycle cut (section 3.1) goes with this pass.
2. **Settle the open points of the `IRGA72` Level-1 re-run.** The re-run is
   complete: 18 runs over 2016 - Sep 2026, one per setup period, in
   `00_DATA/IRGA72-Level-1_fluxnet_2016-2026.09/`, with `2022_2`, `2022_3` and
   `2022_4` as separate runs (notes 7, 12). The runs through `2025_1` read
   `EDDYPRO_BIOMET_CH-LAE_2004-2025.csv` and the `2026_1` run reads
   `EDDYPRO_BIOMET_CH-LAE_2004-2026.09.csv`, which over 2004-2025 differs from the
   2025 file only in model fills, reconstructions and the probe half-hour of
   16 May 2025 (`40_EXPORTS`, comparison section). The wrong calibration gas of
   note 15 (factor 0.974 on the CO2 concentration, 14 Dec 2017 - 15 Mar 2019) was
   corrected during the conversion of the raw data to ASCII with bico, so the
   runs read corrected concentrations. Still open: **`H` from 10 January to 20 March
   2019 (revisit later)**. The
   Level-0 file of `2019_2` yields about 289 half-hours of `H`, but `2019_2` has no
   Level-1 run, so the Level-1 input of the flux chain has no `H` at all in this
   period. Decide whether `2019_2` gets a sonic-only run, as `2018_3` did, and
   whether the `H` of the LI-7500 run `2019_3` (17 Jan - 20 Mar 2019, same sonic)
   fills the rest of the gap; `35_FPPC` would then need that run in its input.
3. ~~**Carry `20_L1_FLUXES/99` to September 2026.**~~ Done 25 Oct 2026.
   `99_IRGA72_L1_MERGED_2016-2026.09` merges the Level-1 runs; where two runs
   overlap at a year boundary it takes each record whole from one run, split at
   midnight, because the runs' values differ there.
   `00_FPPC_IRGA72_INPUT_2016-2026.09` joins it with every column of
   `99` from 1 January 2016 00:15 (the flux columns are empty until 11 January)
   and must be re-run whenever `99` changes. The
   Level-0 merge (`00_L0_CHECKS/IRGA72/01`) still joins its overlapping runs cell
   by cell with `combine_first`; Level 0 is preliminary, so this matters only
   where a Level-0 value is quoted.
4. **Review the `IRGA72` flux chain and the finalize set.** `05_FPPC` (`NEE`, with the
   Pastorello uncertainty), `25_FPPC` (`LE` and `ET`) and `35_FPPC` (`H`) ran on
   2016 - Sep 2026 (26 Oct 2026), all reading
   `00_FPPC_IRGA72_INPUT_2016-2026.09` with the homogenised `TA` and
   `VPD` as drivers; `NEE` uses the fixed 2016-2024 u* thresholds of FP2026.1 until the
   current thresholds are in place (item 18; decided 1 Nov 2026, replacing the decision
   of 26 Oct 2026 to keep them).
   Each writes only the columns it adds, and `99_FPPC_IRGA72_MERGED_2016-2026.09` in
   the same folder merges these (158 columns). `80_FINALIZE/10_FLUXES_and_METEO_2004-2026.09`
   collects the meteo of `99`, the `IRGA72` Level-1 fluxes of `22.1` and that file
   into one file from 2004 (548 columns); release datasets are cut from it by
   period. `80_FINALIZE/20_CH-LAE_FP2026.1_2016-2026.09` cuts the FP2026.1 dataset
   `CH-LAE_FP2026.1_2016-2026.09` (parquet and CSV, with the `20_` prefix), keeping
   the variables with a value in 2016 - Sep 2026; its column names are not final yet.
   The `_INFO.md` files of both give each variable's unit and description, from
   `80_FINALIZE/variable_info.py`; `*_CORRDIFF` and `FILE_TIME_DURATION` are still
   to be checked against the EddyPro documentation. The meteo reaches it only
   through `99`, which merges all thirteen products; `08` to `13` end in December
   2025 until they are extended. It now also collects the `IRGA75` Level-1 fluxes, the opco
   columns and the stage merge of both analysers (to be re-run, section 4.2). Still
   to check: `H` in 2024
   is about a third lower than in the other years.
   Level-4.2 partitioning is not part of this version of the dataset (decided
   26 Oct 2026). On 29 Oct 2026 the `NEE` notebook was renumbered `01_FPPC` -> `05_FPPC`,
   the number of the `IRGA75` chain (`LE` and `H` became `25_FPPC` and `35_FPPC`), and partitioning was switched on in the current processing; it has
   run in both `05`, still with the FP2026.1 thresholds. Before `99` and `80_FINALIZE` run on its output, `variable_info.py` needs
   descriptions of the partitioning columns (`describe_all` stops on undescribed columns), and
   the FP2026.1 cut (`80_FINALIZE/20`) must not be rerun, or must leave those columns out, so
   that the released FP2026.1 stays reproducible.
5. **Decide the candidate list in 3.3**, then freeze the variable inventory and
   write `docs/Variables.md`.
6. **Energy-balance-closure correction of `LE` and `H`** (future session, not part
   of FP2026.1 for now). Pastorello et al. (2020): `EBC_CF = (NETRAD - G)/(H + LE)`
   from half-hours with measured `NETRAD` and `G`, filtered at 1.5 times its IQR, then
   three hierarchical methods (±15-day window at 22:00-02:30 and 10:00-14:30; ±5 days
   and ±1 h; ±5 days in the neighbouring years), giving `LE_CORR`, `H_CORR` and their
   25th and 75th percentiles. The `LE` and `H` random and joint uncertainty of
   ONEFlux belong to the same step (the joint one is built from the `_CORR25` and
   `_CORR75` spread). Needs the `NETRAD` and `G` products at September 2026.
7. **Fill the stub pages**: `Supplementary` is still a stub (out of the sidebar
   since 31 Oct 2026). The other pages,
   including `L1`, `QCF`, `Raw_Data`, `Overview`, `Dataset_Versions`, `Software`
   and `Links`, were written on 27 Oct 2026; `Management_Data` was removed, as
   there are no management data.
8. **Sensitivity of the annual `NEE` sums to the number of XGBoost trees** (future
   session). The number of trees is now chosen by blocked cross-validation (the
   minimum of the error on held-out 14-day blocks; in the runs of 29 Oct 2026, 110, 100
   and 120 trees for `IRGA72` `NEE`, `LE` and `H`, and 90, 100 and 100 for `IRGA75`; the
   count is chosen anew in every run). Between 60 and 110 trees the blocked error changes by less than 1 %,
   but the difference XGBoost - MDS over 2016 - Sep 2026 (`CUT_50`) moves from
   +265 to +685 gC m-2, almost all of it from daytime gaps. Compute the annual sums at
   several numbers of trees (e.g. 60, 80, 110, 150, 250) to see how firm the 110-tree
   result is before publishing; if they spread widely, consider averaging models
   trained with several seeds or tree counts. **First result (T11, T12, 6 Nov 2026, `IRGA75`):**
   50 and 200 trees span about 60 to 120 per year around the 80-tree result, far more than the
   seed spread (results under step 2). No further tree-count runs (decided 7 Nov 2026). Still open:
   whether to state the span as an uncertainty.
9. **Wet-weather gap of the `IRGA75` gap-filling.** Stated in `docs/Issues.md`
   (2016-2017: about 40 gC m-2 apart on shared half-hours, 180-190 gC m-2 per year
   apart gap-filled). Numbers of the first run of chain `05` (29 Oct 2026, before the
   opco fit without `VPD`): -38 gC m-2 shared, 179 (2016) and 194 (2017) gC m-2
   gap-filled. **Superseded (run of 1 Nov 2026, current thresholds):** -16 and -13 on shared
   records, -436 and -370 gap-filled. Of the gap, -347 and -293 lie in records that neither
   analyser measured, and -66 and -75 in records only the LI-7200 measured (item 21). Of the half-hours
   only the `IRGA72` measured, half have no `IRGA75` flux and 30 % an AGC above 90.
   Wetness drivers alone do not help (opco tests). To do: calibrate an adjustment of the filled `IRGA75` values on the
   2016-2017 half-hours where only the `IRGA72` measured (drivers: precipitation in
   the preceding hours, RH, reason for the gap, day or night, `TA`, season), test it
   across years (fit on 2016, check 2017, and the reverse), with and without the
   half-hours with rain, since the shared sonic may be wet then and the `IRGA72`
   fluxes may be affected too. Apply it to 2004-2015 only if it closes most of the
   gap in both directions; otherwise state the bias as an uncertainty of the
   `IRGA75` years (now the state of `docs/Issues.md`). The `RECO` and `GPP` bias of
   the night-time partitioning needs its own adjustment or stays a stated uncertainty.
   Related: the test R² of chain `05` (0.59
   against 0.73 for the `IRGA72`) is lowered by the records with AGC from 50 to 90,
   whose scatter against the `IRGA72` is four to seven times that at AGC 50.
   The QCF 0 and 1 decision (29 Oct 2026) is in `docs/L4.1.md`. Scratch prototypes (29 Oct 2026): gap-filling the `IRGA75` with one
   model over all years plus the `IRGA72` at the `IRGA75` gaps of the other overlap
   year closed 2017 to -13 and 2016 to -92 gC m-2 (cross-year); the rest of 2016 lies
   in cold days of October to December, where the opco correction falls short
   (freezing fog; no opco variant and no fog screen fixed it).
10. **H2O fluxes of the two analysers** (future session; for now both are accepted as
    they are, decided 29 Oct 2026). The difference and its likely cause (tube damping
    in the LI-7200 at high RH) are stated in `docs/Issues.md`. To do: compare the energy balance closure
    (`H + LE` against `NETRAD - G`) of both analysers in 2016-2017, by RH class; the one
    that closes better at high RH has the more realistic `LE`. Also note that the
    `IRGA75` loses more wet half-hours (63 % of half-hours with a valid `LE`, against
    70 %), which biases its gap-filled `LE` low.
    **First result (30 Oct 2026, `90_OVERVIEW/FLUX_ET`):** at RH ≥ 95 % the closure is
    0.74 for the `IRGA75` and 0.52 for the `IRGA72`, and the ratio of `IRGA75` to `IRGA72`
    `LE` rises with RH (2.15 at RH ≥ 95 %). The `IRGA75` `LE` is therefore the more
    complete one at high RH, and its gap-filled `LE` is more likely biased high than low;
    the sentence above needs checking. **Checked (1 Nov 2026):** not supported. Against a climate
    baseline from the LI-7200 years, LI-7500 `ET` lies 131-161 mm per year above, and on shared
    daytime records at RH >= 99.5 % the energy balance closure is 0.69 (LI-7500) against 0.45
    (LI-7200). The `ET` step at the change of analyser (-126 mm) is instrumental. The `ET` anomaly
    of 2008-2010 (+246 to +366 mm) is unexplained. Annual `ET` 2016-2017: 748 mm (`IRGA75`) against
    610 mm (`IRGA72`).
11. **Cold-night `NEE` of the `IRGA75` years** (found 29 Oct 2026 in
    `90_OVERVIEW/FLUX_NEE`; the limitation is now stated in `docs/Issues.md`). Done
    on 29 Oct 2026: opco refitted without `VPD` (with `VPD` it corrected the cold nights
    of 2004-2015 by only about a third of the 2016-2017 value); four fog episodes removed
    by hand in `05`, `25` and `35` (`docs/L3.2.md`); the `NEGNIGHTS` test of whole nights
    added to `IRGA75/05`; it removed 75 nights in the run of 30 Oct 2026, mostly October
    to February. **Relaxed and run on 30 Oct 2026** (both `05`): test 5 removes a record
    below -4 times max(`FC_RANDUNC_HF`, median `PAS20` of the nighttime records of its calendar
    month), for `IRGA75` combined in quadrature with `OPCO_SIGMA` = 1; test 6 removes a night
    whose median lies below -3 standard errors, with n reduced for a lag-1 autocorrelation of 0.2
    and `OPCO_SIGMA` added in quadrature as an error shared by the night (new diive option
    `systematic=`). Removed in the runs: `IRGA72` 43 records (was 182); `IRGA75` 159 records (663)
    and 16 nights, 250 records (75 nights, 1,150 records), all but one night from October to
    February. Annual `CUT_50` XGB sums after the run: `IRGA75` 2004 +40, 2005 +62, 2006 +43,
    2007 -180, 2008 -57, 2009 -57, 2010 -168, 2011-2015 -255 to -338, 2016 -397, 2017 -232;
    `IRGA72` 2016 -159, 2017 +71, 2025 -343. Direct effect on the sums (removed records kept, at
    the current gap-filled values), before any change of the gap-filling models: about -3 gC m-2
    per year for `IRGA72`, -7 to -20 for `IRGA75` (-179 over 2004-2017). In 2016-2017 the new
    night test removes 2 `IRGA75` nights, both with positive `IRGA72` `NEE`, and applied to the
    `IRGA72` none; the old one removed 9, 2 of them on nights where the `IRGA72` was negative too,
    and 11 `IRGA72` nights. It lets through 7 nights (four in December 2016, three in October to
    December 2017) with medians of -0.6 to -5 (one at -7.6 with only 5 values, not tested) on
    which the `IRGA72` read +1 to +4; the uncertainty alone does not single them out (humid-night
    test proposed, item 19). The training screen in `01` keeps the old
    test 5. **Bias checked (1 Nov 2026, on the `05` outputs of 31 Oct, scratch):** after the other
    tests and u* at `CUT_50`, test 5 removes 0.03 % (`IRGA72`) and 0.21 % (`IRGA75`) of the night
    records, test 6 0.09 %, at means of -21, -25 and -9 umol m-2 s-1, far below the noise tail
    (-4 to -8); no measurable upward bias of the night sums (now on `docs/L3.2.md`). A symmetric
    test around `RECO_NT`/`RECO_DT` was rejected (removes 3-4 %, mostly real flushed CO2). **`T2` (2004-2006) re-run with the relaxed tests (30 Oct 2026):** test 5 removes 22
    records (was 160), test 6 5 nights, 71 records (15 nights, 221 records); the inputs to
    Level 3.2 are unchanged. `CUT_50`, XGB, gC m-2: 2004 +36 (was +78), 2005 +69 (+169), 2006
    +44 (+130); `CUT_16` 2006 is -9. The drop of 42 to 100 per year is five times the direct
    effect estimated above: most of it comes through the gap-filling model, which now learns
    from the kept negative night values (62-67 % of the records are filled). 2005 and 2006
    remain sources. **`T3` (2012-2014) re-run the same way:** test 5 removes 26 records (was
    125), test 6 no night (12 nights, 185 records); the lag-1 autocorrelation there is 0.10
    against the 0.2 assumed. `CUT_50`, XGB, gC m-2: 2012 -303 (was -223), 2013 -295 (-155),
    2014 -304 (-141), so -80 to -163 per year, again mostly through the gap-filling. Still open:
    calm cold nights (wind below 2 m s-1,
    below 0 degC) remain about 1 umol m-2 s-1 below the `IRGA72` after the refit; fix in
    opco (cold-night term or more cold training rows) rather than in the chain. The
    period medians in `FLUX_NEE` (+0.08 against +1.67 umol m-2 s-1 below 0 degC) and
    the upper bound of about 50 gC m-2 per year predate the refit; recompute them after
    the merges are re-run (section 4.2).
    **Investigated 3 Nov 2026** (`research/reports/coldnight_2026-11-03/`, parts A-C and a review D;
    cold nights = Nov-Mar, TA < 2 degC; reference an LI-7200 night model trained on 2018-2026
    without RH):
    - **Term:** the spectrally corrected raw covariance w'rho_c' carries the whole bias. The WPL
      terms, storage, CO2 and H2O scale, calibration curvature, mean density, spectral factor,
      time lag and the thermistor air temperature together give at most about 0.1. The WPL thermal
      term has the opposite sign. Not ruled out: heat entering the path that the sonic does not
      see, or a non-thermal signal in the CO2 channel (no raw data to test).
    - **Drivers, in the covariance, nearly independent (r = -0.10):** cloud cover (-2.9 to -3.6 per
      unit of cloudiness from LW_IN and TA), calm air (-2.1 to -2.7 at WS < 1 against 4-6 m s-1)
      and a wet window (AGC >= 56.25, -2.5 to -3.7, 8 % of kept cold records). Frost adds nothing
      robust once cloud is in. opco's heat part depends on wind and removes most of the calm part;
      the cloud and wet-window parts remain in the product. Clear cold nights are about unbiased
      from 2008. The same per-condition bias is present in the overlap.
    - **Time:** with conditions held fixed, no trend or break from 2005/06 to 2016/17 (-0.02 +-
      0.05 per winter). The apparent shrinking to the overlap came from RH-based selections: the RH
      sensor change of January 2016 (Rotronic to CS215) makes RH >= 99.5 % on cold nights 46-78 %
      after and 3-29 % before, also in the homogenised RH. 60-80 % of the low mean of kept
      pre-2016 cold nights is composition (colder winters, which the LI-7200 model also predicts).
    - **Effect in the product:** published cold-night `NEE` 2004-2015 about 1.2 umol m-2 s-1 too
      low, **about -53 gC m-2 per year** (LI-7200 placebo 0 +- 13; an emulator-free cell match
      gives -54); 89 % of it is in gap-filled overcast nights. Nights above 2 degC are not covered
      (the all-night deficit is about -147).
    - **Proposed, not decided:** a night term in opco on cloudiness, zero under a clear sky (about
      +2.2 to +2.5 per unit), fitted on the overlap; a cloud feature for the gap-filler; screen
      wet-window night records (AGC >= 56.25); no RH thresholds across 2016. Without these, state
      about +53 gC m-2 per year as a one-sided uncertainty towards less uptake. To test first: the
      gap-filling rerun with the cloud feature, nights above 2 degC, and why V25 of fppc report B
      (a Burba-type LW night term) nets about 0 on cold nights.
12. **The positive early `IRGA75` years and the size of opco** (evaluated 30-31 Oct 2026). The
    evidence is consolidated in `90_OVERVIEW/FLUX_NEE_IRGA75_EVALUATION` (it links the transfer,
    damping and raw-data notebooks in `30_.../IRGA75/` and the three other
    `90_OVERVIEW/FLUX_NEE_IRGA75_*` notebooks); the full investigation log is in the git history of
    this file (before 31 Oct 2026). Summary (`CUT_50`, XGB, gC m-2 per year):
    - **The gap:** 2004-2006 average +48, 168 above the `IRGA72` years (-120); FLUXNET 175-240
      more negative, Etzold et al. (2011) about 380 more negative; the biometric NEP of 2006-2009
      240-450 above the net uptake of this product.
    - **Ruled out:** analyser damping (at most 34-54 % of the summer daytime gap of 2005-2007), loss
      of covariance in the raw data, the low CO2 reading of 2004-2007 (11-62 per summer, either
      direction), clocks (within ±15 min of MeteoSwiss), opco driver shifts across 2016 (-32 to +5).
      One LI-7500 head (75H-0640) 2004-2017, no exchange or factory recalibration; field
      calibrations, a refastening in December 2010 and two demountings in 2011 are recorded.
    - **opco without `VPD`** is kept: `VPD` = 0 marks the RH probe at its ceiling, not the weather,
      and with `VPD` the cross-year skill is worse. Dropping it is not the main cause of the
      positive early years (with `VPD`, 2004-2006 stay sources).
    - **Size of the correction:** the summer wind test gives s = 0.20 ± 0.48 for 2005-2007 and about
      1 from 2008; the winter test 1.41 ± 0.60 (against the training months) and 1.23 ± 0.30
      (against the middle winters) for 2004/05-2006/07. The wind test is the weaker one. The
      corrected nights lie at 0.79-1.08 of the respiration expected from the `IRGA72` years, the
      uncorrected cold nights at 0.03-0.72; a possible night over-correction (at most 57-118, 2008)
      does not reach the annual sums. The Etzold et al. correction adds 210-302 against 638 for
      opco; with it this product gives -466 to -374 against their -418, so most of the difference
      to them is the size of the correction. The `IRGA72` years support opco in winter.
    - **Against FLUXNET:** +214 in 2005-2015, of which +131 is night gap-filling and +39 the
      negative winter nights FLUXNET keeps; FLUXNET's 2004-2015 winter nights are implausibly low.
    - **Decided for the current processing:** opco unchanged; 2004-2009 kept as processed, without flag or added
      uncertainty; the summers May-Sep 2005-2007 stated as uncertain by 0 to about -200 (done on
      `docs/L1.1.md` and `docs/IRGA75_Comparisons.md`). A real loss of uptake capacity after 2003
      is plausible for 2004-2006 only.
    - **Open:** the QCL periods of 2005 and 2008 as an independent check (item 17); the winter
      night gap-filling of `IRGA75/05` (gap-filled winter nights 0.67 umol m-2 s-1 below the
      measured ones). *Cause found 31 Oct 2026 (scratch `winter_nights.py`):* humidity. The
      LI-7500 loses most humid nights (RH >= 99.5 %: 8 % of its measured, 25 % of its filled
      Nov-Mar nights), and the few it measures read near zero (-0.06 umol m-2 s-1, against 3.28
      for the LI-7200 at the same RH). XGB learns "humid = near zero" and fills the many humid
      nights that way; the RH composition explains -0.65 of the -0.68, within RH classes filled
      and measured agree. In the `IRGA72` years filled and measured nights agree (+0.08). Rough
      effect: 50-70 gC m-2 per year towards uptake in 2004-2015. **Superseded (1-2 Nov 2026,
      item 21):** that estimate covered November to March nights only. Against the climate baseline,
      the night deficit is about -200 gC m-2 per year in all `IRGA75` periods, and it lies mostly in
      gaps without any LI-7500 data (rain). The root is the known bias of
      humid cold LI-7500 nights (`docs/Issues.md`), not the gap-filling; foggy cold nights corrected about 0.5 umol m-2 s-1 too little and clear ones
      too strongly without `VPD` (a longwave fog ratio as driver removes most of it, not usable in
      2004-2005); whether 2004, which starts on 30 March, gets an annual sum; possibly a flag for
      May-Sep 2005-2007; a better correction of the early years in a later version (candidates: a
      climate-expected baseline trained on the `IRGA72` years, satellite greenness, dendrometer
      and inventory data).
13. **Partitioning: minimum records per `Rref` window** (found 30 Oct 2026 in
    `90_OVERVIEW/FLUX_RECO`; a fix in diive). The nighttime method refits `Rref` in
    8-day windows and fits a window from as few as 3 nighttime records
    (`diive/flux/partitioning/nighttime_oneflux.py`, `_reanalyse_rref`, as in ONEFlux). In
    winter such windows give `Rref` near zero (floored at 1e-6) or spikes, and the
    interpolation carries them into the days around: 25 windows with near-zero `Rref`, and
    winter spikes such as 12 January 2006, mostly in the `IRGA75` years. To do: count the
    records per window in the CH-LAE years and choose the count from which `Rref` is stable;
    add an optional minimum to diive (default 3, so ONEFlux is still reproduced); set it in
    both `05`. **Not in the current processing** (decided 31 Oct 2026): it keeps the ONEFlux
    default; deferred to a later version.
14. **Implausible fluxes found in the overview notebooks** (30 Oct 2026):
    - Daytime `GPP` of 2005, 1,786 gC m-2 (`90_OVERVIEW/FLUX_GPP`). Cause (31 Oct 2026): the
      daytime method fits only on measured `SW_IN`, which starts on 14 Sep 2005 (CNR1); January
      to August 2005 get the parameters of the first windows after that, extrapolated onto
      modelled light, and 2004 has no fitted window. **Fixed 31 Oct 2026:** `IRGA75/05` sets
      all daytime partitioning columns to missing before the first measured `SW_IN`
      (`DT_VALID_FROM = '2005-09-14 11:15'`, Step 8, right after the partitioning).
    - Nighttime `H` up to about 800 W m-2, mostly 2013-2016, passes all tests
      (`90_OVERVIEW/FLUX_H`). Candidate: a test of positive nighttime `H` in diive.
    - Extreme candidate outliers in `30_.../99_FPPC_MERGED_2004-2026.09` (found 31 Oct 2026). The
      notebook circles measured half-hours more than 7 robust standard deviations from the 31-day
      median of the same hour (`OUTLIER_K`), about 2 to 90 per flux and year, and removes nothing.
      The most extreme are implausible and still in the record: `NEE` of +35 to +48 and -25 to -41
      umol m-2 s-1, mostly in winter of the `IRGA75` years; nighttime `LE` up to about 800 W m-2
      (e.g. 2011-12-16, 2011-08-05); nighttime `H` up to 800 W m-2 (2015-10-14, see above). To do:
      review the top candidates of each flux; if the chain's tests should have caught them, adjust
      or add a test in diive (e.g. a Hampel filter by hour of day) rather than removing them by hand.
      *Why they pass (31 Oct 2026):* the chain already runs `Hampel(by_time_of_day=True)` (`HAMPEL_2`,
      13 days, ±1 half-hour, 5.5 sigma). (1) Records whose window holds fewer than `min_records` = 10
      values are not tested: about 0.5 % of records, but 12 of the 15 most extreme `LE` candidates,
      the three `H` values of 2015-10-14 and 2 of 15 `NEE`. (2) The others are tested against a window
      still full of the noisy records that USTAR and later tests remove (2007-12-27 `NEE` +35.7: robust
      sd 9 at Level 3.2, z 4; 0.8 in the final series, z 46). *Decided:* the absolute limits stay as
      they are (no nighttime limits). *Added 31 Oct 2026, run 1 Nov 2026:* a third by-time-of-day Hampel
      (`HAMPEL_3`, 31 days, 7 sigma) after `HAMPEL_2` in `05`, `25` and `35` of both analysers, and
      in `variable_info.py`, `docs/L3.2.md` and the version pages. A reconstruction at Level 3.2
      caught 13-15 of the 15 most extreme candidates per flux and flagged about 300 (`NEE`), 430
      (`LE`) and 290 (`H`) records more than `HAMPEL_2`. **Run 1 Nov 2026:** it removed 187 (`NEE`),
      251 (`LE`), 211 (`H`) records of the `IRGA72` and 363, 541, 436 of the `IRGA75`. The night `LE`
      and `H` of up to about 800 W m-2 are gone (largest night `LE` left about 220, night `H` about
      490 W m-2, `IRGA75` winters 2013-2014). **Still open:** night `NEE` of about ±40 to ±49
      umol m-2 s-1 remains (e.g. `IRGA72` 2018-06-18 03:45 +40.3, `IRGA75` 2007-11-25 06:45
      -49.2); review the top candidates in `99_FPPC_MERGED`.
15. **Small fixes**: diive `RidgeLinePlot` places its labels too high. (The analyser line of
    the `FLUX_NEE` heatmaps and the About text of `METEO_TA` were fixed on 31 Oct 2026.)
16. **Docs structure** (review of 31 Oct 2026; the sidebar order, the version pages and the
    PDF are done):
    - A "Start here" page in place of `index.md`, with how to obtain the data, a citation
      and a licence. Neither a citation nor a licence exists on the site yet: needs input.
    - One page of bad and gap-filled periods, taking the table of `docs/L3.2.md` and the
      long gaps of `docs/L4.1.md`; the evidence stays in the Yearly Notes.
    - Split `docs/Yearly_Notes.md`: the EC setup table to a page of its own (update
      `workflow/00_L0_CHECKS/CLAUDE.md`, which names its location), the deprecated versions
      into one table under Dataset versions, and delete the unedited FLUXNET template
      blocks.
    - The counts of unreleased runs were removed from `docs/L3.2.md`, `docs/L3.3.md` and
      `docs/QCF.md` (31 Oct 2026); the notebooks report them.
    - The 2018 flow-module failure: settled 31 Oct 2026. `docs/L3.2.md` lists the removal of
      17-19 May and the failure from 19 May; the long gap of `docs/L4.1.md` starts on 18 May,
      with the removal.
    - Merge `docs/References.md` into `docs/Links.md`.
    - A summary box at the top of each meteo page: the column to use and the known
      limitations, as `docs/Meteo_Data_TA.md` already has.
17. **Check opco against the QCL periods of 2005 and 2008** (noted 31 Oct 2026; research done
    18 Dec 2026, `research/reports/qcl_2005_2008/REPORT.md` in the data folder). Two different
    closed-path Aerodyne QCLAS. **2008 (`QCL-ISO`) is the useful reference:** dried air, CO2 calibrated
    every hour, 10 Hz, valid 16 May to 17 Jun 2008 (published fluxes from 22 May). **2005 (`QCL-L`) is
    weak:** CO2 on the 13CO2 line, not calibrated, probably wet, valid 12 Oct to 4 Nov 2005. `2005_2` and
    `2008_3` hold no QCL data. Setup, coverage and the papers: `docs/Yearly_Notes.md` (2005, 2008).
    Goal (user, 23 Dec 2026): calculate the 2008 QCL fluxes as well as possible and compare them directly
    with the LI-7500. The published regression is not a criterion and is not followed up. Next steps, in
    this order:
    1. Convert `2008_2` again with the fixed bico data blocks (bico commits `146d8ca`, `d7471ba`)
       into a new folder. Columns are then `[QCL-ISO]`, CO2 in ppm. **Binaries copied 21 Dec 2026**
       to `F:\CURRENT\LAE_FP\2008_2_QCL\1-BICO\bin`: all files from `2008051617.b52` to
       `2008061711.b00` in `20_sonic_ghg/2008/05` and `/06` (201 files, 2.87 GB). The copies in
       `10_R3_LI75` were not taken. 141 of the files are the ones the 2025 conversion converted; the
       other 60 are restart files of 29 B to 456 kB. The last file with QCL values is
       `2008061705.b01`. bico range: 2008-05-16 17:52 to 2008-06-17 11:00. File ranges also in the
       remarks of `ec_raw_files.yaml` (`swissfluxnet-metadata`).
       **Converted 21 Dec 2026** (bico 2.0.5, run `BICO-20261221-134837`) to
       `F:\CURRENT\LAE_FP\2008_2_QCL\1-BICO\CH-LAE_2008_2_QCL_BICO-20261221-134837\raw_data_ascii`:
       145 files (56 restart files below 900 B skipped), 24 columns, the QCL CO2
       `CO2_CALIBRATED_[QCL-ISO]` in column 22. No errors. 13 files have no QCL values: 25 May 07:30
       to 26 May 05:01, 29 May 11:00, 2 Jun 15:40 to 23:00, 3 Jun 09:37 and 17 Jun 11:00. The 141
       files that the 2025 conversion also has agree with the scan of `REPORT.md`: the same records,
       QCL CO2 medians within 0.04 ppm, the same LI-7500 values. In the raw data, the LI-7500 CO2 is
       wrong from 4 Jun 17:00 to 5 Jun 05:01 (medians 1100-1700 mmol m-3). The QCL CO2 of the file of
       30 May 11:00 has a median of 0. The screening must remove these records.
    2. Mask the hourly QCL calibration (about 5 min per hour) in copies:
       `workflow/00_L0_CHECKS/QCL-ISO/01_QCL-ISO_mask_calibration_2008.py SRC DST --log <data folder>/workflow/00_L0_CHECKS/QCL-ISO`.
       Check the log: in the regular period only the hourly calibrations should be masked.
       **Run 21 Dec 2026** (script commit `2959894`) on the conversion of step 1. The copies are in
       `...\CH-LAE_2008_2_QCL_BICO-20261221-134837\raw_data_ascii_masked`. A README in that folder
       describes the files. A copy of it is in the bico run folder (`README_raw_data_ascii_masked.md`).
       The README text is also in the repo:
       `workflow/00_L0_CHECKS/QCL-ISO/01_QCL-ISO_mask_calibration_2008_README.md`.
       Result: 10.2 % of the records masked; 914 zero-air dips in 605 hours, 216 departures. Usually
       one calibration per hour; from 22 to 30 May one every 30 min; from 5 to 10 Jun two zero-air
       steps per calibration (113 s apart, the masks overlap). From 23 May, 147 half-hours have more
       than 24 % masked, nearly all from the double zero-air steps (step 4).
       From 18 to 22 May there are 3 to 8 dips per hour (not in the Level-1 period). **Checked 23 Dec
       2026 from 23 May:** the mask misses almost nothing. Only 5 half-hours with a flux have 5 s or more
       beyond 15 ppm from the running median, all with a wet LI-7500 (AGC above 70).
    3. Run fluxrun on the masked copies with the project
       `F:\CURRENT\LAE_FP\2008_2+3\2-FLUXRUN\CH-LAE_2008_2+3_[QCL-ISO]_HS50-B_IRGA75-A_QCL-ISO.eddypro`
       (CO2 column 22 in ppm, H2O from the LI-7500, lag 3-10 s, Fratini in-situ, `max_lack=25`,
       16 May 18:00 to 17 Jun 12:00). Check the tube, separation and time-constant estimates in the
       metadata in the GUI first. **21 Dec 2026:** tube inner diameter set to 11 mm (was 12 mm) in
       both QCL `.metadata` files, from the published flow and Reynolds number. The source of each
       QCL setting is in `docs/L1.1_Reference_Tests.md` (`#qcl-eddypro`). The tube length (50 m) and the
       separation (20 cm north) are still estimates without a source.
       **Open-lag run (Level 0) done 21 Dec 2026,** run folder
       `CH-LAE_2008_2_QCL_OPENLAG_FR-20261221-170343`, no errors. CO2 lag peak 5.95-6.0 s, 1.2 s
       later than the tube transport time of the `.metadata` (4.75 s: tube volume or flow wrong). The
       lag changes in the period: 7.9-9.4 s on 16-18 May, random on 19-22 May (the days with 3 to 8
       calibration dips per hour), about 6 s from 23 May. **Decided 21 Dec 2026: the 2008 Level-1 run
       and the comparison start on 23 May 2008 00:00**, so one lag window covers the whole period.
       **2008 lag window decided 21 Dec 2026: 5.60-6.55 s, nominal lag 5.95 s** (`QCL/35`, half-hours
       with |r| >= 0.2 from 23 May; nominal = histogram peak). **2005 windows decided the same day:**
       CO2 2.50-5.00 s, nominal 3.50 s; H2O 3.00-6.00 s, nominal 3.95 s (wider, the 2005 lags spread
       more). 2005 stays a sensitivity check: direction of the daytime difference, and the scale 0.6
       before 2008. **Level-1 projects set up 21 Dec 2026, not run yet:**
       `2008_2_QCL\2-FLUXRUN\CH-LAE_2008_2_QCL_[QCL-ISO]_HS50-B_IRGA75-A_QCL-ISO.eddypro` (the
       open-lag files, renamed and edited) and the new
       `2005_3_QCL\2-FLUXRUN\CH-LAE_2005_3_QCL_[QCL-L]_HS50-B_IRGA75-A_QCL-L.eddypro`, each with its
       `.metadata`. Changed against the open-lag runs: `tlag_meth=2`, the decided windows, Fratini
       (`hf_meth=4`), biomet data (`use_biom=2`, file in the same folder) and the Level-1 outputs of the
       LI-7500 runs (no full cospectra). 2008: LI-7500 H2O (`col_h2o=11`, `wpl_meth=1`), start 23 May.
       2005: QCL H2O as before. Unchanged: `max_lack=25`. Set by the user in the GUI: separation
       correction after Horst and Lenschow, crosswind and vertical (`horst_lens=2`), and air temperature
       from the biomet Ta (`biom_ta=3`, not the LI-7500 box temperature), both years. `fluxrunsettings.yaml` in both
       folders points to these files, prefix `CH-LAE_2008_2_QCL` and `CH-LAE_2005_3_QCL` (no `LEVEL-1`).
       **Runs done and checked 23 Dec 2026 (both final):** `CH-LAE_2008_2_QCL_FR-20261223-162623` (`max_lack=30`) and
       `CH-LAE_2005_3_QCL_FR-20261223-131037`; FLUXNET files in `00_DATA/QCL-Level-1_fluxnet_2005+2008`
       (identical to the originals), merged in `20_L1_FLUXES/96_QCL_L1_MERGED_2005+2008` (24 Dec 2026). They replace the runs of 21 Dec, in which EddyPro used Moncrieff
       for both years, because Fratini needs the full w/Ts cospectra (`out_full_cosp_w_ts=1`, set 23 Dec).
       - **2008: Fratini applied.** CO2 cut-off frequency 0.63 Hz, equal to a time constant
         of 0.25 s, the value in the `.metadata`. Median CO2 correction factor 1.025 (Moncrieff: 1.038).
       - **2005: Moncrieff applied (EddyPro Error 69).** The spectral assessment fails: no H2O
         cut-off frequency in any RH class, and 41 Hz for CO2. The QCL noise is as large as the CO2 signal
         from about 0.2 Hz. A narrower fit range (tested to 0.15-1 Hz) does not help. All values are the
         same as in the run of 21 Dec; median CO2 correction factor 1.045. `horst_lens=2` has no effect in 2005.
         **Decided 23 Dec 2026: keep Moncrieff for 2005**; a new run cannot give a better correction.
       - Both: lags in the windows, same sonic values as the LI-7500 runs, no effect of the 2008
         calibration mask. The LI-7500 CO2 is not usable on 4-8, 11 and 16-17 June 2008 (AGC up to 94,
         normally 50): filter on the AGC. Comparison: step 4. Start:
       `start_fluxrun.bat -f F:\CURRENT\LAE_FP\2008_2_QCL\2-FLUXRUN` (and `2005_3_QCL`).
       Checks: `workflow/00_L0_CHECKS/QCL/` (below). In
       `F:\CURRENT\LAE_FP\2008_2_QCL\2-FLUXRUN`. It finds the lag of the QCL; the Level-1 run with
       the project above then uses that lag window. Project:
       `CH-LAE_2008_2_QCL_[QCL-ISO]_HS50-B_IRGA75-A_QCL-ISO_OPENLAG.eddypro` and `.metadata`, copied
       from the project above. The changes are those of the ISOFLUX open-lag run (item 26):
       covariance maximum without a default lag (`tlag_meth=3`), Moncrieff spectral correction
       (`hf_meth=1`), no biomet, minimum outputs. Further changes, made in the EddyPro GUI the same
       day: QCL CO2 lag window 0-20 s (EddyPro starts it at 2.75 s, see step 6), no H2O column (`col_h2o=0`), no WPL term (`wpl_meth=0`; the
       QCL CO2 is a mixing ratio), no separation correction (`horst_lens=0`), binned spectra in
       the output (no full cospectra). Use the LI-7500 H2O again in the Level-1 run, for the dry-air
       density. `fluxrunsettings.yaml` in the same folder reads the masked copies and writes run
       folders with the prefix `CH-LAE_2008_2_QCL_OPENLAG`. Start the run without the GUI, because
       the GUI reads its own settings file: `start_fluxrun.bat -f F:\CURRENT\LAE_FP\2008_2_QCL\2-FLUXRUN`.
       That `start_fluxrun.bat` now points to `F:\dev\fluxrun`. The copies in the other period
       folders still point to `F:\dev\flux\fluxrun`, which does not exist.
    4. **Final checks of the 2008 fluxes (23 Dec 2026):**
       - **Half-hours lost to the mask.** From 5 to 10 June and on 15 to 17 June the double
         calibration masks 24.9-25.0 % of the first half-hour of each hour, just at `max_lack=25`. EddyPro
         rejected them. **Run again with `max_lack=30`** (2005 stays at 25): CO2 flux in 1103 of 1222
         half-hours (before: 964), 136 of them from the double calibration, 50 with a good LI-7500 and
         flags 0/1. The other half-hours have the same fluxes (one differs by 0.5, all others by less than
         0.1 umol m-2 s-1). **Use the recovered half-hours:** no significant offset against the others.
       - **Leave out 28 May 2008 14:30 to 29 May 10:30 (found 23 Dec 2026).** The QCL measured a constant
         gas, not ambient air: 365 ppm, standard deviation 0.01 ppm in 10 min (LI-7500: 1.3 ppm), flux
         about 0 in 40 half-hours. EddyPro flags do not show it. It is the only such interval with a flux.
       - **The mask causes most of the extra scatter.** The LI-7500 flux covers the full half-hour, the QCL
         flux only the records outside the calibration. Robust standard deviation of the difference by day,
         `SSITC` 0: 1.3 without a mask, 3.2 with 15 to 25 % masked. With the same records removed from
         the LI-7500 (raw covariances), it is 1.8, and the median difference stays nearly the same. Thus no
         new LI-7500 run is necessary; show the half-hours without a mask as a separate group.
       - **Leave out 10 June 2008 10:30 and 11:00.** The QCL read 505-520 ppm from 10:31 to 11:00, after a
         data gap, and went back to 380 ppm after the calibration at 11:01.
       - **Keep 8 June 18:00 to 10 June 10:00.** The QCL CO2 is about 15 ppm lower than the LI-7500, but
         the offset is steady and the fluxes agree (slope 0.97, r2 0.99, 16 half-hours).
       - **Estimated settings.** With Fratini, the tube length, tube diameter and time constant do not
         change the QCL CO2 flux. The separation (20 cm north, estimate) adds 0.8 % by day and 1.3 % at
         night; 40 cm would add 1.7 % and 2.6 %.
       - Result (AGC <= 55, `SSITC` 0, reduced major axis, without the times above): 2008 QCL = 1.01 x
         LI-7500 + 1.14 (r2 0.96, 259 half-hours; median difference +0.77, by day +0.88). 2005 QCL = 0.91 x LI-7500 + 1.53 (r2 0.92, 134
         half-hours, CO2 gain 1).
    5. **Third comparison notebook, done 23 Dec 2026:** `25_L1.1_OPEN-PATH_CORRECTION/07` (QCL against the
       LI-7500, uncorrected, opco, `a + b H` and the head model, the last two fitted on the other two
       periods). **Decided 23 Dec 2026: use the product `FC`** (with the calibration correction), as in `01`
       to `06`; the result of step 4 uses the Level-1 flux. 498 half-hours, 345 by day; `SSITC` 0 or 1, no
       rain, AGC <= 55, without the two intervals of step 4. LI-7500 minus QCL by day (umol m-2 s-1):
       uncorrected -1.70, opco +1.15 (k 0.47), `a + b H` +0.44, head model +0.54 (95 % intervals of the
       last two just include 0; with `SSITC` 0 only about +1.0, without 0). The uncorrected difference does
       not grow with radiation or `H`, so all corrections are too large in strong sun. Open: smaller
       heating in 2008, or a gain error of the QCL (3 % moves the daytime result by 0.4).
    6. Optional: 2005 as a sensitivity check (`QCL-L`: dilution term with the QCL H2O, gain swept
       0.9-1.1, 12 Oct to 4 Nov 2005). The 2005 calibration shows as missing values, no mask. Why
       2005 cannot set the correction: `docs/L1.1_Reference_Tests.md` (`#qcl-references`). The
       scale 0.6 before 2008 rests in part on the 2005 raw-data comparison, which treated the values
       as dry; check the scale again after this step. **Binaries copied 21 Dec 2026** to
       `F:\CURRENT\LAE_FP\2005_3_QCL\1-BICO\bin`: all files from `2005101208.b55` to
       `2005110412.b29` in `20_sonic_ghg/2005/10` and `/11` (289 files, 1.66 GB; 98 converted in
       2025, 191 restart files of 29 B to 92 kB). bico range: 2005-10-12 08:55 to 2005-11-04 12:29.
       **Converted 21 Dec 2026** (bico 2.0.5, run `BICO-20261221-135111`) to
       `F:\CURRENT\LAE_FP\2005_3_QCL\1-BICO\CH-LAE_2005_3_QCL_BICO-20261221-135111\raw_data_ascii`:
       100 files (189 restart files below 900 B skipped), QCL columns `N2O_[QCL-L]`, `CO2_[QCL-L]`
       and `H2O_[QCL-L]`. No errors or warnings. The 98 files that the 2025 conversion also has
       agree exactly with the scan of `REPORT.md`. The two new files are short restart files of
       1 Nov 2005 (14:53, 230 records; 15:20, 2191 records). The last file, `2005110412.b29`, has
       valid QCL values until 4 Nov 17:00.
       **Open-lag run (Level 0) done 21 Dec 2026,** in
       `F:\CURRENT\LAE_FP\2005_3_QCL\2-FLUXRUN`, run folder
       `CH-LAE_2005_3_QCL_OPENLAG_FR-20261221-170409`. No errors. 1120 half-hours, CO2 flux in 1069,
       H2O flux in 1101. Lag peak (half-hours with |r| >= 0.2): QCL CO2 3.5 s (122 half-hours),
       QCL H2O 3.95 s (215 half-hours). The tube transport time from the settings is 3.41 s (8.5 l at
       149 l min-1). About 9 % of the CO2 lags are at the window limits. These are noise peaks.
       **The open-lag window was not 0-20 s.** With a nominal lag of 0 in the `.metadata`, EddyPro
       takes the tube transport time as the nominal lag and starts the window 2 s below it: 1.41-20 s
       (2005), 2.75-20 s (2008). The physical lag cannot be shorter than the transport time, so this
       cuts nothing. Checked for 2005 on the raw data (21 Dec 2026, scratch script, window -2 to 12 s,
       1079 half-hours): the mean r² of w and QCL CO2 over all half-hours peaks at 3.45 s (3.50 s
       for |r| >= 0.2) and falls on both sides, with no second peak below 1.41 s. The half-hours at
       the 1.41 s limit move to the new limit (27 of 74 at -2.0 s), so they are covariances that rise
       towards the window limit, not real lags. Control: the LI-7500 CO2 peaks at 0.2 s. **Level-0 check notebooks written 21 Dec 2026, not run yet** (the user runs them),
       in `workflow/00_L0_CHECKS/QCL/`, built from the ISOFLUX set: `31` merge (source
       `00_DATA/_OPENLAG/OPENLAG-QCL-Level-0_fluxnet_2005+2008`, both FLUXNET files copied there), `33` fluxes
       and sonic, `35` time lags (the plot function of the other time-lag notebooks; diive `TimeLagAnalysis` was
       tried and dropped, its EddyPro range is too narrow, reported to the diive session) with
       proposed Level-1 windows (2005 CO2 2.5-5.0 s, nominal 3.5 s;
       2005 H2O 3.0-6.0 s, 4.0 s; 2008 CO2 5.0-7.5 s, 6.0 s). No wind-direction or clock notebook:
       the QCL used the main sonic and the same raw files. `33` checks the sonic variables instead;
       `H` differs between the runs, because its humidity correction uses the H2O of each run. Next:
       run the notebooks, decide the windows, set up the Level-1 runs. Project:
       `CH-LAE_2005_3_QCL_[QCL-L]_HS50-B_IRGA75-A_QCL-L_OPENLAG.eddypro` and `.metadata`, made from
       the 2008 open-lag project. Changed: CO2 column 20 as a wet mole fraction (ppm), lag window
       0-20 s; QCL H2O in column 21 (mmol mol-1, gain 1.09) as the H2O; 21 columns. QCL block: tube
       55 m, 14 mm, 149 l min-1, time constant 0.3 s, 20 cm north of the sonic. Run 12 Oct 09:00 to
       4 Nov 17:00, on the converted files (no mask). Nominal lag 0 (set in the GUI). The settings and
       their reasons: `docs/L1.1_Reference_Tests.md` (`#qcl-eddypro`). Start:
       `start_fluxrun.bat -f F:\CURRENT\LAE_FP\2005_3_QCL\2-FLUXRUN`. The 2005 CO2 is wet, so the
       open-lag run already adds the dilution term: `col_h2o=21` (QCL H2O; gain 1.09 against the
       dew-point mirror, Eugster et al. 2007) and `wpl_meth=1`. No temperature or pressure term is
       needed, because the QCL logs a mole fraction. The other settings are the same as in 2008: no
       separation correction (`horst_lens=0`), binned spectra in the output (no full cospectra).
       Remaining for the sensitivity check: the CO2 gain from 0.9 to 1.1.
    7. Afterwards: update the column names in `docs/Yearly_Notes.md` and in `swissfluxnet-metadata`
       (`ec_raw_files.yaml` remarks) to the new conversion; write the results into
       `docs/L1.1_Reference_Tests.md` (`#qcl-references`).
18. **USTAR thresholds of the current processing** (decided 1 Nov 2026). The thresholds of FP2026.1 came from
    REddyProc with `UstarClasses = 30` instead of 20, which lowers them; with the defaults the
    same data give 0.3-0.6 m s-1 per year. Decided: thresholds as low as defensible, from the
    ONEFlux moving point method only (diive `mode='oneflux_mp'`), one set per analyser, as fixed
    values; filter by day and by night. Detection and checks in
    `30_FLUX_POST-PROCESSING_CHAIN/USTAR_THRESHOLD_DETECTION_2004-2026.09`, which runs Levels 2 to
    3.2 of both chains itself (with `HAMPEL_3`; a settings check compares them with the `05`
    notebooks), so it does not need the `05` outputs (run 1 Nov 2026): `IRGA72`
    0.4155/0.5230/0.6451, `IRGA75` 0.3099/0.4356/0.5506. Docs updated (`L3.3`, `Issues`, `Variables`, `Software`, the version
    pages). diive: `UstarReddyProcDetection(ustar_classes=, plateau_fwd=)` added to repeat the
    FP2026.1 runs. **Checks done (1 Nov 2026, sections 8-10 of the detection notebook):** constant
    thresholds per analyser confirmed (the year-to-year spread lies within the bootstrap noise);
    pooling years or seasons rejected; the comparison with `RECO_DT` does not constrain the
    threshold, because `RECO_DT` rises with the threshold of the chain run (kept nights matched it
    near `CUT_16` with the FP2026.1 thresholds, near `CUT_84` with the current ones for the
    `IRGA72`); an independent respiration estimate is still needed; a flush of canopy CO2 after calm
    hours shows for the `IRGA75` only, in few cases (section 6). `USTAR_CUT_50` in `90_OVERVIEW/FLUX_NEE_IRGA75_COMPARISONS`
    and `_EVALUATION` set from 0.304 to 0.4356 and both re-run (1 Nov 2026).
    **Done 1 Nov 2026:** thresholds set in `IRGA72/05`, `IRGA75/05` and `T1`-`T3`; both chains and
    everything downstream re-run (with item 14); the detection notebook confirms the applied
    thresholds, `HAMPEL_3` and an identical Level 3.2. Result: the `IRGA72` years show much less
    uptake (annual `NEE`, `CUT_50`, 2016-2025: +3 to +206 gC m-2 against FP2026.1, mean +88;
    2021 -69), several of them a net source (2016, 2017, 2022-2024); 2018-2024 is now close to
    FLUXNET `VUT_REF`. Docs and notebook findings updated the same day.
    **Changed 2 Nov 2026: one set for both analysers,** detected on the merged record (LI-7500
    2004-2015, LI-7200 2016-2025) with the storage screen: 0.3476 / 0.4811 / 0.6011 m s-1. It
    replaces the per-analyser sets and the set 0.3523 / 0.4860 / 0.5990 detected the same day
    without the screen. Set in both `05` notebooks, the `T` notebooks and
    `90_OVERVIEW/FLUX_NEE_IRGA75_COMPARISONS` and `_EVALUATION`; not run yet. On the records both
    analysers measured they give the same threshold within 0.01 m s-1; the per-analyser sets
    differ only by the years they cover. The clean LI-7500 records (+0.019) and opco V25 (-0.002)
    move `CUT_50` by less than the bootstrap spread (detection notebook section 12).
    **Changed 3 Nov 2026: one set per analyser again,** each from its own complete years: LI-7500
    2004-2017 0.3166 / 0.4294 / 0.5487, LI-7200 2016-2025 0.4155 / 0.5264 / 0.6472 m s-1 (scratch
    run with the notebook's code; the 1 Nov LI-7200 set included 2026). **Updated 4 Nov 2026:** the
    run of the detection notebook with the AGC window 40-65 gives the LI-7500 0.3182 / 0.4350 /
    0.5459 (`CUT_50` +0.0056, above the tolerance of 0.005); declared in the detection notebook, both
    `05`, `T1`-`T3`, the two overview notebooks, the figure script and the docs. The LI-7200 set is
    confirmed exactly. Reason: the annual
    thresholds of the merged record step up after 2017 (mean 0.43 in 2004-2017, 0.55 in 2018-2025,
    Welch p < 0.001); the old criterion (scatter between years below the bootstrap spread) cannot
    see a step. Within the LI-7200 alone, 2016-2017 (0.41) against 2018-2025 (0.55) is not
    significant (two years). Not the analyser, not the sonic change of Dec 2019 (USTAR/WS 6 % lower
    after it), sample size about 0.02 of the 0.11; no fieldbook event. Night `NEE` against `USTAR`
    flattens from about 0.6 m s-1 after 2018 and keeps rising before. Tested settings: the plateau
    criterion 0.99 (Papale et al. 2006) and 0.95 (REddyProc) lower `CUT_50` by 0.002 and 0.011; 9
    TA classes (-0.05) and forward mode 1 (0.22) lower it only by letting noise pass the plateau
    test; not adopted. Scripts and outputs in `research/reports/ustar_step_2026-11-03/` (data folder). Set in both `05`, the
    `T` notebooks, the two overview notebooks (LI-7500 `CUT_50`) and the detection notebook
    (settings, section 2 check, new period table in section 11, text); not run yet.
    **Cause of the step (3 Nov 2026, three scratch investigations, `ustar_jump_*` in the same
    report folder): data composition, not the site.** Not supported: climate (thresholds and night TA
    correlate only through time; no relation within either period or within TA classes; matching
    the TA distribution leaves the step), EddyPro settings (identical in all 37 setup periods),
    measured USTAR (USTAR/sigma_w 0.745-0.757 every year), mounting, night definition, storage,
    slope flows, canopy (no 2018 break). Supported: which nights keep a valid `NEE`. From 2018,
    and most from 2022, the LI-7200 keeps windy nights more often (fewer MISSING and signal-strength
    losses; retention at USTAR >= 0.6 from 0.62-0.66 to 0.74-0.80), while the LI-7500 loses windy
    nights to MISSING, signal strength, SPIKE and ABSLIM. More kept records at high USTAR let the
    plateau test pass later: the season thresholds track the share of kept nights with USTAR >= 0.6
    (Jan-Mar r = 0.89), and thinning 2018-2025 to the 2004-2015 retention per season and USTAR
    class brings the step from about 0.16 to about 0 (main run; random thinning of the same count:
    halfway). On identical records the two analysers agree (2016 0.29 / 0.22, 2017 0.39 / 0.37).
    The LI-7200 2016 value is low because spring 2016 is missing. There is no jump from 2017 to 2018 within the LI-7200
    (0.474 and 0.508, bootstrap spread about 0.09); the split at 2018 was a choice. 2018 is high
    for a windy Jan-Mar (40 % of nights at USTAR >= 0.6, against 30 % in 2017); windy winters give high
    annual thresholds (2007, 2018, 2020, 2022; r = 0.40 over all years). Side finding: SSITC removes the
    low-`NEE` calm nights of the LI-7200 (kept 0.74-0.90 against rejected 0.04-0.37 umol m-2 s-1),
    from 2016 on. Decided 3 Nov 2026: keep the per-analyser sets, although they carry this selection
    (a detection on records harmonised in their USTAR retention would give one set for both). Docs (`L3.3`, `L3.3_Constraints`, `Version_Differences`,
    `Current_Processing`) to be updated after the rerun (section 5, step 4).
19. **Humid-night test for the `IRGA75`** (proposed 1 Nov 2026, not decided). In 2016-2017 the
    LI-7500 night `NEE` lies below the LI-7200 in humid cold nights, whatever its sign (median
    difference about -1.1 umol m-2 s-1 below 0 degC and -0.4 at 0-5 degC at RH >= 99.5 %, -0.6
    to -0.9 at RH 97-99.5 %, +0.2 to +0.9 at RH below 97 % below 10 degC); the AGC does not
    separate these nights. Proposal: a cause-based test in `IRGA75/05` that removes all night
    records with `TA` < 5 degC and RH >= 99.5 %, regardless of sign. It would raise the night
    sum by about 30 gC m-2 per year (0-85 by year) at a cost of about 4 % of the night records,
    and `NEGNIGHTS` would then add almost nothing. Waits for the current run of `IRGA75/05` to
    close. The analysis exists only as scratch scripts and a research report in the external
    data folder: move it into a notebook (the 2016-2017 overlap or `IRGA75/05`) before the docs
    cite it. Related: items 11 and 12. **Not to adopt as proposed** (analyses of 1 Nov 2026, item 20):
    removing these nights widens the gap to the LI-7200 by 29 to 127 gC m-2 per year, because the
    gap-filling then extrapolates even lower. **RH is not homogeneous across 2016 near
    saturation** (item 11, 3 Nov 2026): an RH >= 99.5 % test selects different nights before and
    after the sensor change. With cloudiness from LW_IN instead of RH, the humid-night medians of
    fppc report D are about the same in both eras (-1.06, -1.29, -0.99 instead of -2.0, -2.0, -0.8).
20. **Storage term of the `IRGA75`: concentration screen** (set 1 Nov 2026, **not run yet**). The
    LI-7500 storage term summed to -25 to -196 gC m-2 per year (2004-2017), that of the LI-7200 to
    about zero. Cause: with a wet or blocked optical path the LI-7500 reads 33 to 106 ppm too high
    (AGC above 55, rain), and after the gap that ends such an episode the reading returns over a few
    records; the return entered the storage term as a one-sided flux. New diive options in
    `run_level31`: `concentration_valid` and `restart_screening={'skip_after_gaps': n}`. Runs of
    discarded values between two valid readings are replaced by their mean, which keeps their sum.
    Set in `IRGA75/05` (Settings `STORAGE_*`, Step 3: AGC up to 55, no rain in the previous 3 h, RH
    below 99.5 %, not the first 3 records after a gap) and mirrored in the USTAR detection notebook
    (`CHAIN_INPUT['IRGA75']['storage_screen']`, checked against `05`). Test run of the chain (scratch,
    `CUT_50`): storage sums -5 to +39 per year (mean +13); annual NEE +70 per year in 2004-2015 and
    +118 in 2016-2017, which closes about 120 of the 408 gC m-2 per year gap to the LI-7200 in the
    overlap; 2004-2006 become stronger sources (+125 to +226). To do: rerun `IRGA75/05`, `25`, `35`,
    `99`, the stage merge, `80_FINALIZE/10`, the detection notebook (its Level-3.2 check against the
    `05` output fails until `05` is rerun) and the overviews; then update `docs/L3.1.md` and the
    version pages. The test variants `T1`-`T3` do not have the screen. A lower AGC limit for the flux
    (55 or 60 instead of 90) was tested and not adopted: alone it changes the sums by -88 to +128
    per year with mixed signs. Analyses: research reports `fppc_insights_2026-11-01` in the data folder.
    **Robustness (1-2 Nov 2026):**
    - Over 54 settings (AGC 50-60, rain 1-6 h, with or without RH, skip 2-4), the mean storage sum
      2004-2015 stays within -10 to +9 gC m-2 per year.
    - Settings derived from 2016 alone or from 2017 alone leave both years within -44 to +12 of the
      LI-7200 storage. Without the screen the difference is about -500.
21. **Remaining biases of the `IRGA75` after the storage screen** (tested 1-2 Nov 2026 in scratch,
    not adopted). Reference: a climate baseline of day and night `NEE` trained on the LI-7200 years
    (report E); anomalies in gC m-2 per year.
    - **Night: about -210 in every `IRGA75` period** (LI-7200: -39 to +32). The deficit lies in the
      gaps where the LI-7500 measured nothing, mostly in rain. Its model never sees fluxes in rain,
      while the LI-7200 measures them.
      - The opco variant V25 (night heat term from `LW_IN`) changes little.
      - Filling the humid gaps (RH >= 99.5 %) from a LI-7200 model (donor fill) halves the deficit
        and closes the overlap gap to about -100. It also adds +85 to +120 by day, and its effect
        in 2004-2015 cannot be checked.
    - **Day: +208 to +365 in each year 2004-2009, -109 to +120 from 2010** (LI-7200: -278 to +147).
      - The uncorrected flux of 2004-2009 matches the baseline, so opco probably over-corrects these
        days.
      - The summer wind test of `OPCO_TRANSFER_CHECK` gives s = 0.05-0.40 in 2005-2007 and 1.0-1.2
        in 2008-2009 (noise about ±0.6 per year), so it places the step two years earlier than the
        baseline does. No setup change is recorded at either date.
      - Scaling the daytime opco term of 2004-2007 by 0.2 brings those days to -112 to -8. 2008 and
        2009 stay at +219 and +297, and the annual sum jumps from -393 (2007) to +51 (2008).
      - Search for a dated cause (2 Nov 2026, report H): no recorded change of the sensor or its
        mounting explains the step at 2009/2010. The time lag (+0.05 s in every wind sector) and
        the cooler voltage change in 2009, both from the data acquisition or the electronics; the
        re-fastening of December 2010 shows in no signal. The only dated candidate is the
        maintenance of autumn 2007 for the low wind-test years 2005-2007, without a mechanism and
        against the winter test. Not a basis for a correction. To add to section 5 of
        `OPCO_TRANSFER_CHECK` at its next run.
    - **All three together** (storage screen, daytime scaling, donor fill): +34, +48 and -39 in
      2004-2009, 2010-2015 and 2016-2017, a homogeneous record; `NEE` 2004-2015 averages +62
      against -18 for the LI-7200 years. The homogeneity is largely by construction, since the
      baseline comes from the LI-7200 years and a real change of the forest would be removed too.
    - Recommended for the current processing: state both biases as uncertainties. If the corrected series is
      wanted, publish it as a sensitivity column. The QCL data needed to test the early years
      exist (item 17): 2008 is usable, 2005 weak.
    - Analyses: `F_concentration/report.md`.
22. **Audit of the open-path corrections and tests of three fixes** (2 Nov 2026, scratch, **not
    decided**). Full record: `research/reports/open_path_audit_2026-11-02/REPORT.md` in the data
    folder, with all scripts and outputs.
    - Five checks (EddyPro Level 1, opco code and target, the LI-7200 2016-2017 as reference, the
      chain Levels 2-4.1, literature): all correct or small (below about +-50 gC m-2 per year),
      except the transfer of the daytime opco correction (about +500 per year, fitted on the
      2016-2017 head), probably +330 to +440 too large in 2004-2007. A CO2 zero step of the LI-7500
      on 19 Dec 2007 is the only measured change of the analyser and coincides with the step of the
      wind test.
    - The LI-7500 years carry a day bias (too high, 2004-2009) and a night bias (too low in every
      period: wet gaps filled at 1.5 against 4.8 umol m-2 s-1 measured by the LI-7200, storage term)
      that cancel.
    - Tested: day fix (the Etzold et al. 2011 correction instead of opco by day before 2007-12-19), storage screen,
      wet-night fill (Lloyd-Taylor on own dry nights, or LI-7200 donor). All three together give
      0 / +24 / -30 gC m-2 per year for 2004-2009 / 2010-2015 / 2016-2017, in line with the
      LI-7200 (-18); 2008-2009 stay at +110 to +140.
    - Open: which fixes to adopt, and 2008-2009 (options in section 6 of the report). Supersedes
      the recommendation of item 21.
23. **Divergence of night-time and daytime partitioning: a link to the USTAR filter** (noted 3 Nov
    2026, hypothesis, not tested). Section 9 of the detection notebook: night `NEE` reaches
    `RECO_DT` at a `USTAR` of 0.6-0.9 m s-1 and exceeds it by up to about 60 % above; at the
    current median threshold the kept nights lie 11 % below `RECO_DT` (LI-7200) and 4 % above
    (LI-7500). Both methods depend on the filtered nights, but differently: `RECO_NT` is fitted
    to them directly, so it takes over their level, which keeps rising with `USTAR`; `RECO_DT`
    takes only its temperature sensitivity from them and its reference respiration from the
    daytime light response. A difference between `RECO_NT` and `RECO_DT` (and between `GPP_NT`
    and `GPP_DT`) may therefore follow from the threshold and from the `USTAR` distribution of
    the kept nights, rather than from the partitioning models.
    - To check after the rerun: `RECO_NT` - `RECO_DT` per year and per `CUT_16`/`_50`/`_84`
      scenario (does the difference change with the threshold?); the same difference per `USTAR`
      class of the kept nights; whether years with more kept nights at high `USTAR` diverge more;
      the part of it from flushing after calm hours (section 10).
    - **Checked 8 Nov 2026** (`research/reports/uptake_2026-11-08/R_reco_ntdt/`, scripts and tables):
      partly confirmed. Kept-night NEE rises with `USTAR` without levelling off (NEE/`RECO_NT` 0.70 to
      1.45 for the LI-7500, 0.85 to 1.21 for the LI-7200, also in summer and under sustained
      turbulence). But `RECO_DT` rises with the threshold by about as much as `RECO_NT` (through
      `RREF_DT`), so `RECO_NT - RECO_DT` stays at about -170 (LI-7500) and -300 to -380 (LI-7200)
      gC m-2 per year for `CUT_16`/`_50`/`_84`. No link across years to the `USTAR` of the kept nights
      (|r| <= 0.31); flushing after calm hours touches 5-8 % of the kept nights and does not explain
      it. About half of the difference sits on daytime records and `E0_DT` is 20-60 % above `E0_NT`,
      so the divergence points to the models. Each threshold step raises both RECO estimates by
      about 15 %.
    - If confirmed, state it in the docs (L4.2 and Known limitations) as a cause of the
      divergence, and as one more reason why `RECO_DT` cannot decide the threshold.
24. **Ambient variables and H2O flux of the `IRGA72` runs 2016-2018** (found 3 Nov 2026,
    `research/reports/coldnight_2026-11-03/D_review/`, scripts `d06*`; affects FP2026.1).
    - The runs `2016_2`, `2016_3`, `2017_1+2` and `2018_1` declare `col_air_t=13`, the LI-7500
      thermistor in the shared raw files, so `TA_EP`, `PA_EP`, `RH_EP`, `AIR_DENSITY`,
      `SPECIFIC_HUMIDITY` and `H2O_MIXING_RATIO` equal those of the `IRGA75` runs. From `2018_2`
      the biomet TA is used. `H2O_MIXING_RATIO` is in every run the biomet RH converted at `TA_EP`,
      not an analyser reading; the LI-7200's own mean is `H2O_MEAS_MEDIAN`. The thermistor reads
      2-3 K warm, so the dry-air density of those runs is about 1 % low, and FC, H and LE about
      1 % low in magnitude. This is small, but it is an inhomogeneity of the reference.
    - **The `IRGA72` H2O flux of `2016_2` (11 Jan - 26 May 2016) is about zero.** Monthly medians:
      `FH2O` 0.002 to 0.024 mmol m-2 s-1, `LE` -0.2 to 1.0 W m-2, against 0.17 to 0.73 and 8 to 32
      for the `IRGA75` (checked 3 Nov 2026 on `IRGA72/00`); from June 2016 both are of the same
      order. **Largely known (checked 3 Nov 2026):** `docs/L3.2.md` lists 11 Jan - 26 May 2016 as
      the LI-7200 start-up (installation, low sample flow, blocked inlet filter), removed from
      `NEE` and `LE` of the current processing; FP2026.1 flags the low-flow periods (`Version_FP2026.1.md`), and
      its Level-3 `LE` of March and April 2016 is empty. Left to check: the FP2026.1 `LE` of 22 to
      29 January 2016 (Level-3 median 5.3 W m-2 in January), which neither list covers.
    - Conclusions that used `H2O_MIXING_RATIO` as an LI-7200 reading are void: the phase-1 check
      of the self-heating investigation ("LI-7500 within 1 % of the LI-7200"), part B's "LI-7500
      H2O 15-20 % high", and the H2O anomaly of fppc report F. The phase-3 H2O gain uses
      `H2O_MEAS_MEDIAN` and stands, but its anchor cannot be checked against the LI-7200.
    - To do: decide whether the next Level-1 rerun of these setup periods sets `col_air_t` to the
      biomet TA.
25. **Too little daytime uptake of the `IRGA75` years** (7 Nov 2026, scratch, on the product run of
    4 Nov and T4; **not decided**). Full record: `research/reports/uptake_2026-11-07/REPORT.md` in
    the data folder, scripts `inv1`-`inv5`.
    - Where: `IRGA75` period mean minus the `IRGA72` mean of 2016-2025 (gC m-2 per year, `CUT_50`,
      product fill), May-Oct day / May-Oct night / Nov-Apr day / Nov-Apr night: 2004-2006 +303 /
      -50 / +136 / -40; 2007-2009 +136 / -64 / +87 / -17; 2010-2015 +68 / -69 / +18 / -3; 2016-2017
      +66 / -77 / -2 / -47. A daytime gap, mostly in the growing season; the nights are too low in
      every period and hide part of it. At heat scale 0.84 the Nov-Apr days fall to +73 / +48 / -30 /
      -49; the May-Oct days change by 30-45 only.
    - Cause: at matched summer middays (Jun-Aug, SW_IN 500-800, TA 15-25, VPD 0.5-1.5, u* >= 0.55)
      the raw `W_CO2_MEAS_COV` is about 25 % smaller in 2004-2007 than in 2016-2017, rising
      gradually with a step of about -3 umol m-2 s-1 between 2007 and 2008. The opco bias (-2.6 to
      -3.4) and the WPL terms (about +10) are constant. Present in every wind sector. Whether it is
      real (lower light slope, `ALPHA_DT` 0.05-0.07 against 0.08-0.12, FC/LE 10-15 % lower) or
      instrumental (CO2-channel sensitivity before the 19 Dec 2007 calibration) is not decided;
      Etzold et al. (2011), the biometric NEP and a GPP rise of about 35 % within a decade argue
      against a real change.
    - Ruled out: gap-filling (the fill matches the measured records per light class; seeds and tree
      counts, T7-T12), wind sector, spectral correction, time lag, geometry, WPL. USTAR by day
      leaves 50-65 % of the summer daytime modelled, but the fill is unbiased.
    - Side findings: the head excess `TA_EP - TA`, day minus night, is 1.07-1.13 K in 2004-2007
      against 1.3-1.7 K from 2008, which fits s_day 0.76 for 2004-2007. The `SW_IN` clear-sky ratio
      is about 5 % lower before 2014 with the same CNR1; not explained.
    - **Overnight tests of 8 Nov 2026** (`run_tests_T13-T14.sh`, all without error; comparison in
      `TESTS_T13-T14_COMPARISON_2026-11-08`; analyses in `research/reports/uptake_2026-11-08/`, scripts
      and tables only, no report file). Period mean minus the `IRGA72` mean of 2016-2025 (-23),
      2004-2006 / 2007-2009 / 2010-2015 / 2016-2017:
      - Product: +349 / +142 / +15 / -60. T4 (heat scale 0.84): +251 / +61 / -72 / -152.
      - T13 (heat scale 0.76 before 2008, 0.84 from 2008): +206 / +48 / -72 / -157. The lower early
        scale adds about -45 per year in 2004-2007; the May-Oct days of 2004-2006 stay at +262.
      - T14 (daytime covariance of 2004-2007 divided by the matched-midday gain, 0.74 / 0.80 / 0.83 /
        0.77): -165 / -44 / +18 / -48. Annual NEE 2004 -474 and 2007 -443, against +248 and +123 in
        the product. The gain removes the gap and overshoots by about 160 in 2004-2006, since it is
        applied to all daytime records of the year; an upper bound, as intended. 2005-2009 minus
        Etzold et al. (2011): product +633, T4 +548, T13 +522, T14 +357.
      - (a) Step at 19 Dec 2007 (`A_step2007/`): none that the data resolve, in CO2 or H2O. The
        recovery from 2004-2007 to 2008-2009 fits a single break in May-Jul 2008 (at or after the
        16 May 2008 calibration) or a ramp of about +4 % per year equally well. The deficit is in the
        CO2 fluctuation amplitude (`CO2_MEAS_SIGMA` 12-17 % low), not in the w-c correlation (2-7 %),
        and in CO2 more than H2O (-15 % against -4 %, relative to 2011-2015). The three readings of
        the 19 Dec 2007 check lie on a line, so calibration nonlinearity explains at most 1-3 %.
        Against a gain error: summer nights of 2004-2007 equal 2008-2015 (ratio 1.01 +- 0.11), and
        the winter density slope is not lower before 2008. **New:** from winter 2011/12 the raw
        winter CO2 covariance no longer scales with w'T' (density slope 1.2-1.4 before, 0.0-0.9
        after); this bears on opco's heat term, which uses constant parameters. Cause not identified.
      - (d) `SW_IN` homogeneity (`D_swin/`): the CNR1 steps up by about +4 % (3-5 %) between late
        Oct 2012 and mid-Apr 2013, best estimate late Mar to mid-Apr 2013. The co-located PPFD and the
        potential radiation do not move, so it is the sensor (MeteoSwiss Laegern has its own step of
        about +4 % in 2011; NABEL was not compared, checked 10 Nov 2026); the later level
        continues into the CNR4 (Dec 2021). Suggested factor 1.04 on measured `SW_IN` from 14 Sep 2005
        to 1 Apr 2013, none on the 2004-2005 fills. The "5 % lower before 2014" of the clear-sky p95
        is this step plus weather. Not the cause of the uptake gap: it falls inside the `IRGA75`
        years and would act the other way. Side findings: a meteo logger clock offset of about -10 to
        -15 min from about Jan 2009 to Aug 2012, apparently uncorrected (dating and the EC check in
        `ROADMAP.md` R2, deferred); a low-sun excess of 8-17 % in winter 2013/14, gone by May 2014.
    - **Raw-data investigation of 9 Nov 2026** (`research/reports/raw_hf_2026-11-09/REPORT.md` in the
      data folder; 8,710 raw files of 2004-2008 and 2016-2017, against the QCL of Oct 2005 and May-Jun
      2008 and the LI-7200 of 2016-2017; covariances reproduce EddyPro with a median ratio of 1.000):
      - Gain of the LI-7500 against the reference: Oct 2005 0.90-1.08, 2008 1.01-1.07, 2016-2017
        0.97-1.04. No low gain in 2005, so T14 (0.74-0.83) is not supported as a correction.
      - Heat scale, with the loss of reference covariance separated: 2016-2017 0.9-1.0, which confirms
        opco and explains why 0.84 widens the parallel-period difference of half-hours measured by both
        (-5 to -48); 2008 about 0.8 (0.45-1.2), compatible with 1; Oct 2005 0.4-0.7 in the least affected
        subset (interval 0.13-1.10) and about 0 at high radiation.
      - LI-7500 alone, matched summer middays: CO2 and H2O covariances of 2004-2007 about 21 % lower
        than in 2008 and 2016-2017, `w'T'` unchanged; lag, cospectra and signal strength show no fault.
      - No reference exists for 2004, 2006 and 2007. The May-Oct daytime gap of 2004-2006 has no
        instrumental cause in the raw data.
      - **Test T15, 10 Nov 2026** (`run_tests_T15.sh`, comparison in `TESTS_T15_COMPARISON_2026-11-10`;
        daytime heating part 0.6 before 2008, unchanged from 2008, no gain correction). Period mean
        minus the `IRGA72` mean of 2016-2025, 2004-2006 / 2007-2009 / 2010-2015 / 2016-2017: product
        +349 / +142 / +15 / -60, T15 +125 / +84 / +17 / -50. For 2004-2006 the Nov-Apr days go from
        +136 to -4 and the May-Oct days from +303 to +222; the nights stay at about -50. The years from
        2010 and the parallel period (-394 against -407) are unchanged within the refit of the fill.
        2005-2009 minus Etzold et al. (2011): +517, product +633. Annual NEE 2007 -41 and 2008 +126
        (product +123 and +143), so the switch adds a difference at the turn of 2008.
      - **Decided 10 Nov 2026:** the best-supported scale is applied. `IRGA75/01` (version 3) multiplies
        the daytime heating part by 0.6 before 2008 (`HEAT_SCALE_EARLY`, `HEAT_SPLIT`), with checks
        that only the day part changes. No gain correction. It took effect with the full rerun of 10 Nov
        2026 (`01`, `05`, `99`, overview notebooks; section 5, steps 1-3); the switch stays at 1 Jan 2008. The range 0.4 to
        1.0 goes into the stated uncertainty. Still to update: `docs/Issues.md`, `docs/L1.1.md` and
        `docs/L1.1_Approaches.md`, which describe the factor 0.84 for 2004-2015 as uncorrected.
    - Still open: the winter density slope after 2011. The `SW_IN` factor and the clock offset are
      deferred to a later release (`ROADMAP.md` R1 and R2, with corrected dating). Independent constraints (biometric data of Etzold et al. 2011, TreeNet,
      MODIS/Landsat greenness, FLUXNET2015 CH-Lae) are not available at present (8 Nov 2026), so the
      question real or instrumental cannot be decided from outside data.
    - Options if no mechanism is found: fix the nights together with the days (wet-night fill in
      place, a cloud term proposed), and state the per-year daytime uncertainty in step 3; T14 as the
      bound of a matched-condition scaling of 2004-2007, only as a sensitivity column.
26. **A closed-path reference in the `IRGA75` years: LI-7200, Sep 2010 to Jul 2011**
    (recorded 9 Nov 2026 from the fieldbook and e-mails; **data found 13 Dec 2026**). Evidence, with the
    documented and the inferred parts separated: `docs/Yearly_Notes.md`, section 2011. The analyser
    was already running at the 16 Dec 2010 calibration; it was serviced and its data downloaded on
    3 May 2011, and its data were downloaded again on 30 Jun 2011. No removal is recorded; e-mails of
    23 Jun and 18 Jul 2011 suggest that it, or a further unit, went to Davos. The EC setup table
    does not list it.
    - **Found (13 Dec 2026).** The raw files of the ISOFLUX project are in
      `F:\CURRENT\LAE_FP\ISOFLUX_IRGA72_2010_2011\` (68.6 GB, not yet moved). Inventory and proposed
      structure: data folder, `research/reports/isoflux_2010-2011_inventory/REPORT.md`. In brief:
      - A separate EC system: LI-7200 (head 72H-0126) with its own Gill R3-50 sonic logged in the
        auxiliary inputs, about 7 m from the LI-7500, 1 m unheated tube, 15 slpm; 49 m height in the
        2011 MATLAB routine. Tube diameter and inlet-sonic separation are not documented.
      - 20 Hz LI-COR text files, 30 min each, in eleven monthly RAR archives (29 GB packed). All
        concentrations, cell temperature, pressure, flow and diagnostics are present.
      - **16 Sep 2010 16:10 to 20 Jul 2011 11:58**, about 99.5 % complete; longest gap 8.7 h. The
        16 Dec 2010 calibration, the 3 May 2011 service and the 30 Jun 2011 download are visible.
        The 15 Mar 2011 sonic problems concern the HS-50 of the main system, not this sonic.
      - To handle: the analyser clock (offsets -80 s to +34 min, reset at least once), a failed inlet
        thermistor (23 Oct - 16 Dec 2010, 15-20 Jul 2011), and analyser drift by July 2011 (zero
        -7.6 ppm, H2O span coefficient changed by 14 %).
    - **Decided (13 Dec 2026).** Work stays in `F:\CURRENT\LAE_FP\ISOFLUX_IRGA72_2010_2011\` for
      now. The raw files are used exactly as logged; faults are handled in the EddyPro settings. The
      field files were renamed once to `CH-LAE_ec-isoflux_yyyymmdd-HHMMSS.txt`. System `isoflux`,
      setup periods `ISOFLUX_2010_1` and `ISOFLUX_2011_1`. Setup, column map and known issues:
      `SETUP.md` in that folder; raw-file table and notes: `swissfluxnet-metadata`,
      `filegroups/raw/ch-lae/ec_raw_files.yaml` (system `isoflux`).
    - Next: Level 1, then the comparison with the LI-7500, corrected and uncorrected, as for the
      QCL periods (item 17). Level 0 is done (below). Still open: the role of these fluxes (reference only, or also in the
      product) and the undocumented setup values (tube diameter, height, sonic orientation).
    - **Decided (16 Dec 2026): fluxes from the molar densities, not the logged dry mole fractions.**
      EddyPro converts the densities to dry mole fractions with the cell pressure and the outlet
      temperature as cell temperature (variant B of `SETUP.md`, for all periods). The logged dry
      mole fractions use the analyser's cell temperature, which reads about 4 K high while the inlet
      thermocouple was failed (about half of `ISOFLUX_2010_1`), so they are about 1.5 % high there.
      Where the sensor worked the two differ by less than 0.05 %. Reasoning in `docs/Yearly_Notes.md`,
      section 2011. To check in the Level-0 output: EddyPro converted sample by sample (no open-path
      WPL), and the CO2 mole fraction shows no step on 23 Oct or 16 Dec 2010.
    - **Level 0 done (16-17 Dec 2026).** Both periods ran with fluxrun (lag window 0-10 s). Output in
      the data folder, `workflow/00_DATA/_OPENLAG/OPENLAG-IRGA72-ISOFLUX-Level-0_fluxnet_2010-2011/`. Checks
      in `workflow/00_L0_CHECKS/IRGA72-ISOFLUX/` (`21` merge, `23` fluxes against `IRGA75`, `24` wind
      direction and clock, `25` time lags). EddyPro rejects 8 of the 9 half-hours with foreign
      records itself; 2011-07-20 11:30-12:00 has a flux and must be excluded at Level 1 (`21`).
    - **R3-50 orientation (17 Dec 2026, `24`):** north offset **14 deg** for the Level-1 `.metadata`
      (Level 0 used 0 deg). It is the median of the paired half-hourly difference to the main
      sonic (north offset 209 deg), from the half-hours before 3 May 2011, both sonics at least
      1 m s-1. The difference depends on the wind sector (about 7 to 17 deg); the mean of the
      sector medians is 12.5 deg. If the main sonic was at 206 deg (note 5), subtract 3 deg. The
      2011 MATLAB routine used 4 deg.
    - **Clock (17 Dec 2026, `24`):** at half-hour resolution the wind speeds of the two sonics
      agree best with no shift until April 2011, then with the ISOFLUX label one half-hour ahead
      in part of the time; the rough estimate grows from about 15 min (April-June) to about 30 min
      (July), as the clock checks say.
    - **Clock correction (done 17 Dec 2026):** Level 1 reads time-corrected copies of the raw files,
      on the main-system time base, so that both systems cover the same half-hours. The offset
      comes from cross-correlation of the two sonics (1-s means), a straight line in each of 5
      segments, with 4 jumps at site visits. The originals in `10_RAW/` are not changed. Method,
      offsets and the 4 intervals left out: `SETUP.md`, section 5, in the ISOFLUX folder; scripts
      `24` to `28` there.
    - **Level 1 and comparison (18 Dec 2026):** Level-1 merge `20_L1_FLUXES/97`.
      Comparison with `IRGA75` in the new stage `25_L1.1_OPEN-PATH_CORRECTION/` (`01` ISOFLUX
      2010-2011, `02` LI-7200 2016-2017, same code). opco fits its training period 2016-2017 but
      over-corrects 2010-2011 (fitted scale k 0.74 against 0.98).
    - **Results of `25/03` to `25/06` (18 Dec 2026).** Summary page `docs/L1.1_Reference_Tests.md`;
      consolidation `research/reports/selfheating_tests_2026-12/` in the data folder.
      - opco does not transfer: residual +0.50 µmol m-2 s-1 in 2010-2011. It is not the default
        for 2004-2015.
      - The B08 term explains 21-35 % of the bias. `USTAR` adds nothing after `H`, so the u* classes
        of SCOP are not supported.
      - Two corrections without a reference transfer between the periods: `a + b H` (the same
        coefficients in both) and the head model of `04` (residual -0.04 and -0.39 in the other
        period).
      - A cold and humid tail (RH ≥ 95 %) remains after every model. Under the same conditions it
        is larger in 2016-2017. Systematic uncertainty in a year without a reference: about
        ±0.25 µmol m-2 s-1 (±95 gC m-2 per year), from two periods only.
      - H2O: no gain correction and no self-heating correction (`06`). The higher open-path flux in
        humid and cold air is a loss in the closed-path tube. This replaces the gain of 1.05 in `05`.
    - **State of the decision (19 Dec 2026).** Recommended, not decided: the head model for CO2, with
      `a + b H` where `LW_IN` is missing (2004 and most of 2005), and opco kept beside it. Not in the
      product. The 20 Hz raw-data correction was not tested; all candidates correct the 30-min
      fluxes. Open:
      - the tail: flag it and fill it in the gap filling, or the humid offset of `05`;
      - before 2008: whether the heat scale 0.6 (section 5, items 2 and 5) is still needed with the
        head model; the scale was set for opco;
      - the -1.1 µmol m-2 s-1 left on cold days in unsaturated air in 2016-2017 (2010-2011: -0.3);
      - the mechanism: heat in the path, or a CO2-specific response of the head; testable with the
        20 Hz data of 2016-2017.
    - **Names of the corrections (decided 24 Dec 2026).** "opco" is only the software package.
      - **TREE:** the correction of the current product, called opco so far (`opco.physmodel`).
      - **HLINE:** `a + b H`, by day and at night (`LinearBias` in `opco.biasmodels`).
      - **HEAD:** the head model (`HeadBiasModel` in `opco.selfheat_physics`).
      - **BURBA:** the published terms of Burba et al. (2008), B08 so far (`opco.literature`).
      - **SCOP:** the u* classes of FP2021 (diive `ScopOptimizer`; in opco `ClassScale` with
        `bulk_surface_heat`).
      - **+HUMID:** add-on, the humid offset (`OffsetBias`), for example HLINE+HUMID. **NONE:** no
        correction.
      - To do: use the names in the docs and the stage 25 notebooks, and in opco. The column
        `FC_L1.1_OPCO` is renamed with the rerun of the chain. Older entries of this plan keep "opco" for
        TREE.
    - **Stage 25 rebuilt (26 Dec 2026).** Each notebook starts with why, result and consequence. `common.py` holds the shared
      code (pairs, opco input, test scheme, plots). The old notebooks `01` to `07`, `10` and `11` are in
      `_archive/25_L1.1_OPEN-PATH_CORRECTION/`; **older entries of this plan mean these old numbers.**
      - `00` reference pairs. `01` QCL 2008, `02` ISOFLUX 2010-11, `03` LI-7200 2016-17: the LI-7500 against each
        reference. `04` the error in all periods.
      - `20` published corrections, `21` HLINE, `22` HEAD, `23` humid air, `30` all corrections compared, `40` H2O.
      - `31` annual and cumulative CO2 sums, `32` the winters 2012 to 2016. Still to build: `99` final correction, which writes the
        corrected flux for the chain. TREE (`30_.../IRGA75/01`) moves here later.
      - **Fit and test (26 Dec 2026):** fit on 2010-11 and 2016-17, every half-hour counts the same. Weights are not
        needed: they change the mean correction by 36 (HLINE) and 8 (HEAD) gC m-2 per year. 2008 is only a test.
    - **Results of the rebuilt notebooks (26 Dec 2026).** Mean error left by day in 2008 / 2010-11 / 2016-17
      (umol m-2 s-1), never fitted on the tested period:
      - no correction -1.81 / -2.29 / -2.81; HLINE +0.32 / +0.15 / -0.54; HEAD +0.34 / -0.20 / -0.48; TREE
        +0.99 / +0.60 / -1.03. Typical size over day and night: 1.72, 0.42, 0.30, 0.72.
      - **Published corrections:** none has the right size in all periods; BULK is the best (58 to 100 % by day).
      - **Humid air:** below 5 °C and from RH 99 %, HEAD leaves -5.2 (2010-11, only 183 half-hours) and -3.1
        (2016-17). +HUMID corrects too much in warm humid air. Without these half-hours the uptake is 2 and 3 % too
        large instead of 8 and 13 %. They are 5 % of the good half-hours of 2004-2015, 20 % in December. Open: why
        their share grows from 2-4 % (2004-2007) to 9-11 % (2013, 2014). **Answered in `32`:** weather, MeteoSwiss agrees.
      - **Annual sums (`31`, gap-filled with MDS, accepted half-hours and storage of the current product):** mean 2004-2015
        in gC m-2 per year: no correction -550, TREE -21, HLINE -79, HEAD with HLINE -135, **recommended -62**. The rerun of
        TREE is identical to the MDS series of the chain.
      - **Recommended correction (28 Dec 2026):** HEAD, with HLINE where an input is missing; no half-hours below 5 °C and from RH
        99 %; a bad `H` replaced at night by the gap-filled `H` (WPL heat term), by day the half-hour removed. The extra steps
        remove 9 % of the accepted half-hours and repair 6 %.
      - **Test against the LI-7200 in 2016 / 2017, all fitted on 2010-11** (LI-7500 minus LI-7200): recommended +29 / -70;
        HEAD with HLINE without the extra steps -144 / -233; HLINE -118 / -213, TREE -161 / -210. With the same steps, HLINE
        +70 / -32 and TREE -25 / -149. **The gain comes from the extra steps;** the annual sums do not separate HEAD and HLINE.
        No visible step in January 2016.
      - **Problem found (`32`, 26 Dec 2026): `H` is often wrong from Dec 2011 to Feb 2016.** In these winters 12 to 20 % of the
        half-hours at night have |H| above 150 W m-2 (other winters 3 to 6 %; 1,614 W m-2 on 21 Dec 2014 at 15:15). The
        CO2 flux of the LI-7500 follows `H` there, through the WPL term. This is probably the "switching error" of
        `docs/L1.1.md`, whose cause was not known. TREE has a term for it, HEAD and HLINE do not.
        - Effect: CO2 release Nov 2014 to Mar 2015 of 765 gC m-2 with HEAD and HLINE but without a treatment of `H`, 406 with TREE; the
          LI-7200 winters are 310 to 495.
        - **Fix (decided 28 Dec 2026):** repair at night, removal by day (by day the repair leaves -3.7 / -2.8 umol m-2 s-1 in
          winter). Winter 2015: 474 gC m-2; winter 2012: 564, above the LI-7200 range.
        - Tested without success (scratch): outlier filter (653); leaving out implausible `H` (223, one-sided
          selection); HEAD plus the full WPL term in weeks with the error (328, but -5 umol m-2 s-1 by day against
          the references).
        - Next: raw sonic data of these winters (work machine, `F:\CURRENT\`): temperature spikes, water or ice,
          cable, settings; what changed about March 2016. If `H` can be repaired, recompute Level 1. If not, add the
          `k` term of TREE to HEAD in opco. The filters of the product leave 2 to 3 % of such values in `H` (nights,
          2012-2016).
      - **Better treatment of humid air? (28 Dec 2026, `research/reports/humid_air_ideas_2026-12/REPORT.md`)** The LI-7500 loses
        the CO2 signal in cold, saturated air (probably water in the path or on the windows), so no correction works;
        keep deleting. The night repair of a bad `H` is part of `31` since 28 Dec 2026. A fill with XGBoost and fog
        drivers was tested on 28 Dec 2026 and is worse (see Next, point 2).
      - **H2O:** no self-heating correction, about ±4 %. The QCL of 2008 has no H2O of its own (it is the LI-7500
        signal). The flux of May 2008 to Dec 2010 can still be about 10 % too high (autumn 2010 only).
      - **Recommended, not decided:** HEAD, with HLINE where an input is missing (all of 2004, 74 % of 2005, 6-16 %
        of 2006-2015), and removal of the cold, saturated half-hours and of those with a bad `H`.
    - **Models in opco (checked 25 Dec 2026 at `02224dd`):** `opco.corrections`, eight corrections by name
      (`get_correction("HEAD+HUMID")`), all run on the CH-LAE record and the reference pairs. The humidity limit
      is the setting `humid_rh`. New are three that need no reference: **BULK** (published bulk heating term),
      **WANG** (a line on `H` from cold-season LI-7500 data) and **OECHEL** (BURBA with another mix for the
      lower window).
      - First look, mean difference by day in 2008 / 2010-11 / 2016-17 (umol m-2 s-1), each fitted without the
        tested period: none -1.81 / -2.29 / -2.81, HLINE +0.32 / +0.13 / -0.59, HEAD +0.33 / -0.22 / -0.58,
        TREE +0.99 / +0.67 / -0.92, SCOP +0.68 / +0.75 / -0.90. No fit: BULK (Jarvi) 0.00 / -0.34 / -1.19,
        BURBA -1.01 / -1.41 / -1.93. +HUMID with a limit of 99 % does not help clearly.
      - HEAD needs `LW_IN`: missing in 2004, in 74 % of 2005 and in 6-16 % of 2006-2015. `predict(fallback=)`
        takes HLINE there and marks these half-hours.
    - **Air temperature for all corrections (decided 24 Dec 2026): `TA_T1_47_1_HOMOGENIZED_gfXG`.** The raw
      series is 1.32 K lower before 21 Jan 2016. `03` to `07` used it for HEAD, SCOP and BURBA, so their
      numbers change a little. The pair file holds the homogenized series as `TA`.
    - **To fix before the final run:** the flux chain does not run with the current diive. diive
      removed the Hampel option `by_time_of_day` on 22 Dec 2026 (`6165239e`); the `IRGA72` and `IRGA75`
      chains and the u* detection use it.
    - **Filters for the final correction (decided 24 Dec 2026).** Fit on lightly filtered data, judge on
      fully filtered data.
      - **Fit:** leave out only half-hours in which an instrument did not work properly: `SSITC` above 1,
        rain, bad periods of the reference, and an LI-7500 AGC outside 40-65 % (as in the chain; new for
        2010-2011 and 2016-2017, where it removes 1-2 % of the pairs).
      - **Not for the fit:** the u* filter, because both analysers see the same air and the correction is
        applied before that filter; and the outlier removal, because it removes the half-hours with the
        largest LI-7500 error, so the error would look too small.
      - **Judge:** fit the correction without 2016-2017, run the LI-7500 of these two years through the full
        chain (filters, gap filling), and compare its annual sums with the LI-7200. This also shows how
        much of the error in humid air is left after the outlier removal and the gap filling.
      - **Check (24 Dec 2026, scratch):** the AGC filter and u* >= 0.32 m s-1 do not change the
        conclusions. Mean difference to the reference with the notebook filters / with AGC and u*
        (umol m-2 s-1): opco +0.50 / +0.67 (2010-2011), -0.12 / -0.09 (2016-2017, its training period),
        +0.92 / +0.95 (2008); `a + b H`, fitted on the other periods, -0.13 / 0.00, -0.52 / -0.42,
        +0.42 / +0.41. The error in humid air (RH >= 95 %) stays at about -2 umol m-2 s-1 in 2010-2011
        and 2016-2017, so it reaches the chain.
    - **Next.**
      1. **Docs, done 28 Dec 2026, not built:** new page `L1.1_Open_Path_Issues.md` (all open-path problems, solutions, recommended
         correction), `L1.1_Reference_Tests.md` rewritten on the new notebooks, links in the other pages updated. The figures come
         from the stage 25 notebooks (`save_docs` in `common.py`).
      2. Fix the flux chain for the current diive (see above) and run it with the recommended correction (quality filters
         and XGBoost gap filling). `31` uses the filters of the current product and MDS, so its sums are not final.
         **Gap filling tested (28 Dec 2026, `research/reports/gap_filling_test_2026-12/REPORT.md`):** for the LI-7500, MDS is closer to
         the LI-7200 than XGBoost (filled minus measured LI-7200 -0.55 against -1.13 umol m-2 s-1; sums 2016 / 2017 +29 / -70 against
         -40 / -224 gC m-2). Fog drivers make XGBoost worse. Removing cold, saturated air helps with both methods. **Decided by the user:
         one method for the whole record, XGBoost.** Joint model tested (28 Dec 2026, part 2 of the report): XGBoost trained on the own
         years plus the wet half-hours of the LI-7200 years, separate day and night models, 300 trees, several seeds. Filled minus
         reference -0.45 (2016-17) and -2.06 (2010-11, ISOFLUX), as good as MDS (-0.55 / -2.07) and better than the chain setup
         (-1.05 / -2.80). It also works for the LI-7200. The model for all years is in stage 25, notebook `33`: mean 2004-2015
         -35 gC m-2 per year, 2016-2025 +7 (MDS -62 / -87, product XGBoost 2016-2025 -23). Next: check the fill of the LI-7200 years, build it
         into diive, then test it with the chain. Check the tree
         selection of diive too: 60 to 80 trees pull the fill towards uptake.
         - **Reminder (user, 28 Dec 2026): when the final fluxes exist, update the section "Effect on the annual sums" of
           `docs/L1.1_Open_Path_Issues.md`** (cumulative plot `L1.1_OP_cumulative.png`, drawn by notebook `33`, table, text, "Preliminary" box). Draw the plot
           from the final fluxes; keep the uncorrected LI-7500 line and the LI-7200 from 2016. Also update `L1.1_Reference_Tests.md`
           (annual sums).
         - **Work machine, open: check the raw sonic temperature of the winters 2012 to 2016** (Dec 2011 to Feb 2016). Look at a few bad
           half-hours first, for example 21 Dec 2014, 05:15 (`H` 901 W m-2) and 15:15 (1,614 W m-2). If the temperature can be repaired, run
           EddyPro again for these periods; this replaces the night repair of `31`. The self-heating correction itself stays on the
           30-min fluxes. Not a condition for the final chain run, but do it before the release if possible.
      3. Decide before 2008: is the heat scale 0.6 of TREE still needed with HEAD?
      4. **Done 26 Dec 2026 (`31`):** cumulative NEE over the whole record, no visible change of slope in January 2016. Repeat
         with the final chain.
      5. Decide the correction, build `99`. Then step 2 of stage 25: move opco (`30_.../IRGA75/01`) and its tests
         there, let `30_.../IRGA75/00` read the output of 25, and update the `L1.1` links.
    - **Literature (18 Dec 2026):** self-heating and open-path corrections, all relevant papers read
      in full: `research/reports/selfheating_literature_2026-12/REPORT.md` in the external data
      folder, with `selfheating_literature_2026-12.bib` and `reading_notes/` (page and table
      locations). PDFs: `F:\Sync\luhk_work\dev-data\opco-data\references\OP SELF-HEATING\files\`.
      Main points: fit the residual against H (or w'T') in both periods, not only a scale (an
      additive H-scaled error can explain k 0.98 against 0.74); a fitted Burba fraction is
      comparable only within one surface-temperature model; Etzold et al. (2011) give no fraction
      for CH-LAE. The entries cited by `docs/L1.1_Reference_Tests.md` are in `docs/references.bib`.
      Open input: the mounting angle of the LI-7500 (the tests use 15°). The main sonic was heated
      from 03:00 to 08:00 below 2 °C.
    - **Main-system clock (found 17 Dec 2026, open):** the manual clock readings of the ISOFLUX
      visits disagree with the offset against the main system by about +6 to +8 min (Jan/Feb 2011)
      and about -2 min (May/Jun 2011). If the reference was correct time, the main-system EC clock
      was wrong by minutes in 2010/2011. The drift against the main system changed on 15 Mar 2011,
      the day the new MOXA was installed, which points to the main-system clock. To check against
      the meteo data. Docs: `docs/L0.md`, section "Clock of the IRGA72-ISOFLUX system"; notebook
      `workflow/00_L0_CHECKS/IRGA72-ISOFLUX/26`.
    - **Time lags (decided 17 Dec 2026, `25`):** Level-1 settings, per period (CO2 = `.metadata`
      column 8, H2O = column 9; `tlag_meth=2` as in the main system's Level-1 runs):

      | Period | CO2 window | CO2 nominal | H2O window | H2O nominal |
      | --- | --- | --- | --- | --- |
      | `ISOFLUX_2010_1` | 0.05-1.00 s | 0.35 s | 0.10-5.00 s | 0.30 s |
      | `ISOFLUX_2011_1` | 0.05-1.00 s | 0.35 s | 0.10-5.00 s | 1.00 s |

      Nominal lag = peak of the lag histogram (most frequent lag), as for the other periods. The H2O
      window ends at 5 s because lags of 4-5 s occur clearly more often than random lags (cold
      half-hours: median 3-4 s). No further split: the CO2 lag is constant, also across the service
      of 3 May 2011, and the H2O lag changes with temperature, not at a date.
    - **Inlet-sonic separation (16 Dec 2026):** estimated from the site webcam (14 Mar 2011): inlet
      next to the sonic post, about 0.2 m below the centre of the R3-50, within about 0.1 m
      horizontally. In the `.metadata` as north 0, east 0, vertical -20 cm. Images and estimate:
      `00_DOCS/photos/` in the ISOFLUX folder; `docs/Yearly_Notes.md`, sections 2010 and 2011.
    - **To do after the fluxes are computed:** move the ISOFLUX raw files to the internal raw data
      server, with a README (setup, periods, renames, known issues), as for the other raw data of
      the site. Which files go (field and laboratory files, documents, EddyPro settings) and the
      folder layout there are decided then.
    - Limits: the comparison is system against system (other sonic, 7 m apart), so `H` of the two
      systems is compared first. The period covers mid-September to July only. It includes the last
      three months of the +30 % H2O gain of May 2008 - Dec 2010 and its end on 16 Dec 2010, so it
      tests that gain directly; it lies after the low covariance of 2004-2007 (item 25).
27. **Setup facts from `swissfluxnet-metadata`, not stored twice** (decided 16 Dec 2026).
    - **Rule.** The `swissfluxnet-metadata` repository (`F:\dev\swissfluxnet-metadata`) is the single
      source of the site and setup facts: instruments, setup periods, heights, separations,
      orientations, raw-file faults and their dates, clock offsets, events, setup photos, each with
      its source. This repo keeps the decisions and results of the flux product (which fluxes, the
      processing choices and why, removed half-hours, lags, figures, deprecated versions). Where a
      page needs a setup fact, it reads it from the metadata at build time and does not restate it.
      The flux processing guide follows the same rule.
    - **No link possible** (the metadata repository is not public). The build therefore stages from
      the metadata, as `build_notebooks.py` does for the notebooks: copy the needed photos and
      generate the setup text from a pinned metadata commit into `docs/`, render, then clean the
      staged files. The page names its source and commit in text. Only fields that the metadata
      scripts treat as public are rendered (`SENSITIVE` in `sites/instruments.py`), and
      `check_no_names.py` still runs. If the metadata repository is missing, the build stops with a
      clear message. The note numbers differ between the Swiss FluxNet web table and the YAML (for
      example ISOFLUX notes 1-4 = 25-28) and have to be mapped. Alternative, not decided: publish the
      metadata's own HTML pages (instrument overview, EC raw files) and link to them.
    - **Photos** go to the metadata repository, as resized copies (about 150-350 kB) in
      `filegroups/raw/<site>/images/`, with a YAML list (file, date and time, what it shows, which
      instruments or notes, original path). Originals stay on the server. The three ISOFLUX webcam
      images now in `docs/images/` (`CH-LAE_2010_isoflux_webcam_*`, `CH-LAE_2011_isoflux_webcam_*`)
      and the copies in `F:\CURRENT\LAE_FP\ISOFLUX_IRGA72_2010_2011\00_DOCS\photos\` move there
      once the staging exists.
    - **Step 1: reconcile `docs/Yearly_Notes.md` with the metadata. No information may be lost.**
      Section by section, find each setup fact of the Yearly Notes in `ec_raw_files.yaml` or
      `instruments.yaml`, or add it there. Where the two disagree, settle it from the source
      (fieldbook, file names) and record why. Known disagreement: the July 2013 timestamp shift is
      "about 14.5 h" in the Yearly Notes (section 2013) but "6 hours subtracted" in note 8 of
      `ec_raw_files.yaml`, which also states that the web page's own example is a shift of 7.5 h.
      Product content stays in the Yearly Notes as it is (for example the 2013 figure and its effect
      on the FP2021 fluxes, the deprecated-version tables, the periods removed by hand).
    - **Step 2:** generate the setup table and the per-period setup text of the Yearly Notes from the
      metadata. A handwritten section is replaced only after the generated one covers all of it,
      checked by comparing the two.
    - **Step 3:** reduce duplicates elsewhere, for example `SETUP.md` of the ISOFLUX folder to the
      run-specific values (column map, variants, EddyPro choices). Nothing is moved before step 1 is
      done.
28. **New meteo screening from 2020, for `FP2027.1`** (decided 16 Dec 2026; `ROADMAP.md` R7). Status
    report and plan: `research/reports/meteo_rescreen_2020/REPORT.md` in the external data folder.
    - **Why.** Products `01` to `06` take 2020-2021 from `meteoscreening_mst`. The MeteoScreeningTool
      read delivered CSV files, so these years cannot be reproduced from the raw bucket. The tower
      screening of 2024 is in the database, but no notebook for it is in this repo. The raw data were
      uploaded again on 10 Dec 2026 into `ch-lae_raw_new`, with the decisions D1 to D67 of
      `swissfluxnet-metadata` (`filegroups/raw/ch-lae/README.md`).
    - **What the new bucket changes for the product fields (2020 on).** `TA`, `RH`, `PA`, `PPFD_IN`
      and `PREC_TOT` at 47 m are identical, except the day 2020-01-01 (D11). `SW_IN` and `SW_OUT` get
      the gains 0.9237 and 0.8922 from 14 Dec 2021 to 7 Jan 2022, and `LW_IN`/`LW_OUT` have no data
      there (D4). FF1: four more days in March 2021 (D48), the FF1 clock in 2026 (D47), restart rows
      left out (D49). The new 0.3 m probe from 4 Mar 2025 is `SWC_FF1_0.3_3` and `TS_FF1_0.3_3`
      (D43). The 35 m witness `TA_T1_35_1` is 0.5 K lower from 27 May 2021 to 10 May 2022 (D27).
    - **Decisions.** Read `ch-lae_raw_new`. Overwrite `meteoscreening_diive` in `ch-lae_processed`.
      Screen again every variable that has a `diive` screening now: `TA`, `RH`, `PA`, `SW_IN`,
      `PPFD_IN`, `LW_IN`, `SW_OUT`, `LW_OUT`, `PREC_TOT`, and FF1 `SWC`, `TS`, `G`. One notebook per
      variable for 2020-2025; the 2026 notebook follows when 2026 is complete. Until then the meteo
      products end on 31 Dec 2025. Delete the `diive` values of `SWC_FF1_0.3_1` and `TS_FF1_0.3_2`
      from 4 Mar 2025, so that each period has one field name. Flag, do not correct: the CNR4 fan
      that does not run from 7 Feb 2024 (`SW_IN`, `SW_OUT`), the CS215 shield on the wrong terminal
      until 13 Jun 2022 (`TA`, `RH`), the warm drift of `TS_FF1_0.6_1`, and `TS_FF1_0.05_4` at the
      surface. Corrections are decided at the harmonisation.
    - **Before the radiation products use the new bucket:** find out why `12` disagrees with D4.
      `12` finds the levels of the 24-day CNR4 window not consistent with the old constant still in
      use. Until this is explained, the window keeps its "unverified" flag in `01`, `06`, `12` and
      `13` (section 6).
    - **Order.** Template update (raw bucket as a setting); tower screening; FF1 screening (re-run
      `00_SWC_FF1_PROFILE_RAW` first); comparison of the old and new screening per field and year;
      the products in the order of `workflow/10_METEO/CLAUDE.md`, with the `mst`/`diive` boundary at
      1 Jan 2020 and `PERIOD_END = 2025-12-31 23:45`; then `99` and `40_EXPORTS`. The 2022-2023,
      2025 and 2026.09 screening notebooks are retired. Values of 2004-2019 must not change.
    - **Flux side.** Decide after the comparison whether the `IRGA72` Level-1 runs from 2020 and the
      flux chain are run again with the new biomet file.
    - **Open.** The repair date of the CNR4 fan (question to the site team, metadata README Q2).
29. **Inconsistencies between the docs pages** (found 17 Dec 2026 in the STE rewrite of `docs/`;
    check later, when the processing is further). About 50 items, page by page with line numbers:
    `research/reports/docs_consistency_2026-12/INCONSISTENCIES.md` in the external data folder. The
    line numbers refer to the pages of 17 Dec 2026. Nothing is fixed yet. The main items:
    - USTAR thresholds of the `RECO_DT` comparison: `L3.3` and `L3.3_Constraints` give different
      threshold sets.
    - LI-7500 years: "2005-2019" (`L3.3` text, `Software`) against "2005-2017, 2019" (`L3.3` table).
      LI-7200 years: "2016-2024" once in `IRGA75_Comparisons`, "2016-2025" elsewhere.
    - Periods removed by hand: `Current_Processing` does not list the low flow
      of 5-20 Dec 2022 and `LE` of 23 Jan - 29 Feb 2016 (both in `Version_FP2026.1`).
    - `Yearly_Notes` (2013): a shift of "about 14.5 hours", but the example shows 7.5 h (also item
      27, step 1).
    - `L1_EddyPro_Settings`: run ID `Leve-1_FR-20261023-145907` (typo?).
    - `L4.1`: gap 1-22 Jan 2016, but the LI-7200 record starts on 11 Jan 2016.
    - CNR1: `SW_OUT` says one constant 10.03 for all four channels until 2021, but `SW_OUT` and
      `LW_OUT` also give a factor 12.83 from June 2016.
    - Record counts: `TA` 382,167 and `RH` 382,181 measured records from the same probe.
    - Photo credit: a real name in the captions and file names in `Site_Info`, `Yearly_Notes` and
      `index`. `check_no_names.py` does not find it. The repo rule allows no real names.
    - Sentences left unclear in the rewrite: `L3.3` ("keeps rising with `USTAR` above 1"),
      `Meteo_Data_PPFD_IN` (tower against station, logic looks reversed), `Meteo_Data_LW_IN` (28 %
      of the CNR1 factors given for the CNR4), `Meteo_Data_RH` ("All of it was reconstructed from
      NABEL"), `Meteo_Data_SWC` ("asserts all three" after four facts). To confirm: `Yearly_Notes`
      2011, "its binary files" now reads "the binary files of the main system".
30. **Documentation split: flux product, flux processing guide, metadata** (proposal of
    16 Dec 2026, nothing decided or changed yet). Report:
    `research/reports/docs_split/REPORT.md` in the external data folder, with 15 moves (section 7)
    and 8 open questions (section 8). The setup facts part is decided in item 27. Still open:
    - The guide's `QCF.md` contradicts diive `qcf.py` and this product: the code gives `QCF` 1 for
      one to three soft flags and 2 for more than three (report, move 1).
    - The product links the homepage chain page (4 links) and never the guide. Replace them with
      guide links (moves 2 to 6).
    - General methods now only in the product (open-path correction approaches, storage drift
      mechanism, night-test reasoning) could move to the guide (moves 9 to 11; question 2).
    - Site-fact disagreements between the product and the metadata (elevation 689 against 682 m,
      CNR1 factor in `Instrumentation.md:80`, TA/RH change date, July 2013 shift): move 12.


## 6. Open questions

Carried here because each blocks a scope decision or a published statement.

- ~~**How far back do `SW_OUT_T1_47_1` and `LW_OUT_T1_47_1` reach?**~~ Answered, and
  the first answer was wrong. Only the **raw** fields begin in 2020; the
  MeteoScreeningTool wrote both channels into `ch-lae_processed` back to
  **2005-09-14**, because it read CSVs rather than the raw bucket. `SW_OUT` and
  `LW_OUT` are therefore 2005-2025 products. The same is likely to hold for any
  other field whose raw record looks short, so check `meteoscreening_mst` before
  concluding a record is recent.
- ~~**Are the raw `G_M1..M3_0.05_1` fields the same plates as the processed
  `G_FF1_0.025_1..3`?**~~ Answered by `11`: they are, and over the timestamps they
  share the screened series is bit-identical to the raw one, so "screened by the
  MeteoScreeningTool" means "passed through unchanged" there. That overlap is only
  about 14 % of the pre-rebuild record.
- ~~**Does `G` carry a storage term above the plate?**~~ Decided: no. `11` estimates
  the term and reports its size instead, because adding it would need a measured bulk
  density and a soil temperature above the plate, and this site has neither. An
  energy-balance closure computed from `G` is therefore a closure at plate depth.
- **`G` around 2011/2012: the correction does not make the record homogeneous, and
  the daily-record panel of the dashboard shows it.** Three facts, all from the
  exported file. At the 2012 acquisition change the median daily amplitude of
  plates 1 and 2 falls by three to four times, from 8.4 and 10.3 W m-2 in 2011 to
  2.6 and 3.3 in 2012 and 1.2 and 1.8 in 2013, while **plate 3 does not follow**:
  it runs 15.7, 12.1, 10.8 across the same years. And the reconciled column swings
  between adjacent years, 4.8 in 2011, 5.7 in 2012, 3.4 in 2013, 5.5 in 2014, which
  no soil does. Part of what this entry originally described in 2011 was a separate
  fault, since found and flagged: plate 2 read backwards from June to December 2011,
  and the reconciled column averaged it with plate 1 and nearly cancelled. Those
  records now carry flag `5` and the 2011 swing reads 4.8 rather than 2.0. The 2012
  change itself is unaffected and still unexplained.
  So whatever happened in 2012 did not happen to all three plates equally, and the
  per-calendar-month gains do not repair it. Notebook `11` already reports the
  symptom from the other side: its gain hold-out, fitted on odd years and scored on
  even ones, misses by up to 69 % inside a single setup, which is what a gain
  contaminated by climatology rather than describing an instrument looks like.
  Until this is understood, treat the amplitude of `G` as not comparable across
  2011/2012 in either the measured or the reconciled columns, and do not read a
  trend through it. Three things to try: whether plate 3 escaping the change
  identifies what changed, since it is the plate discarded in 2021 and the only one
  excluded from the reconciled column; whether the fieldbook's 2012-04-25 program
  "with corrected multipliers and offset" names channels anywhere; and whether the
  amplitude loss is a gain change or a loss of coupling, which the plates' response
  to a rain event or to a clear-sky day would separate. Section 3.2.
- **What is `LW_*_COR_T1_47_1` in `ch-lae_processed`?** A longwave correction from
  earlier work that neither `06` nor `13` uses. `13` established only that the raw
  field is already fed from the logger's temperature-corrected channel; what the
  separately stored series adds is still unknown.
- **The 24-day CNR4 window, 14 Dec 2021 - 7 Jan 2022.** The radiometer was exchanged
  on 14 December and its constants reached the logger program on 7 January, so the
  conversion in force between those dates is not established. It now touches four
  products (`01`, `06`, `12`, `13`), all of which flag the interval rather than
  correcting it. `12` tests it against MeteoSwiss and finds the levels **not**
  consistent with the old constant still being applied, which bounds the error but
  does not identify the constant. A correction has to be applied to all four channels
  together. `docs/Instrumentation.md`.
- **What moved `LW_OUT` at the December 2021 exchange?** `13` measures a step in the
  annual means at the CNR1 to CNR4 change and flags it rather than correcting it,
  because nothing measured through the change. Whether it is the instrument or the
  conversion cannot be separated with what is on site.
- **Does the tower barometer or Lägern drift?** After the January 2016 step, the
  departure of tower `PA` from the barometric formula against Lägern grows from
  +0.017 kPa in 2016 to -0.061 kPa in 2025 and -0.074 kPa in January to September
  2026. The formula is computed from Lägern's own pressure, so `05` cannot say
  which side moves, and after 2018 there is no NABEL barometer to separate them.
  The product is exported as measured. Section 3.1.
- **Which CNR1 was on the tower?** `docs/Instrumentation.md` and `06` give SN 020484,
  which is also what the logger program comments say, but the fieldbook row recording
  the 14 December 2021 exchange names CNR1_020522 at a different location. Probably a
  GIN bookkeeping artefact, unreconciled.
- **Sonic orientation from `2005_2`**: note 5 records a possible change from
  209° to 206° and asks for verification. Unresolved, and it falls in the
  `IRGA75` era. `workflow/00_L0_CHECKS/CLAUDE.md`.
- **Was there ever a CO2 profile at the tower?** The storage term of Level 3.1 comes from the CO2
  concentration at one height, so it may miss CO2 that builds up in the canopy in calm hours and is
  flushed out when turbulence returns (item 18, section 10 of the detection notebook: a sign of it
  for the `IRGA75`, none for the `IRGA72` after the rerun of 1 Nov 2026; few calm cases). A better storage term needs a CO2 profile. Ask whether one ever
  existed, and for which years.
- ~~**Shifted raw-file timestamps, July 2013.**~~ Handled in the current processing in
  `30_.../IRGA75/00`, which moves the flux records back by 7 h (`docs/Yearly_Notes.md`).
  The raw files still carry the wrong names: a new Level-1 run from renamed files
  would need that shift removed from `00`.
- ~~**Is `H` in the dataset?**~~ Yes: `35_FPPC` in both chains. Section 4.1.
