# raw_data_ascii_masked: 2008 QCL files without the hourly calibration

This file is a copy of the README that goes with the masked files of the run of 21 Dec 2026, in
`F:\CURRENT\LAE_FP\2008_2_QCL\1-BICO\CH-LAE_2008_2_QCL_BICO-20261221-134837\raw_data_ascii_masked\README.md`.
A second copy is in the bico run folder, `README_raw_data_ascii_masked.md`. Keep the three copies the same;
only the paths are different. The paths below are absolute.

**Summary.** These files are copies of the 2008 files in `F:\CURRENT\LAE_FP\2008_2_QCL\1-BICO\CH-LAE_2008_2_QCL_BICO-20261221-134837\raw_data_ascii\`. In the copies, the QCL gas values of
the hourly calibration are `-9999`. Use these files to calculate fluxes with the QCL.

## Why the mask is necessary

The isotope QCL (`QCL-ISO`) measured beside the LI-7500 from 16 May to 17 June 2008. Once per hour,
for approximately 5 min, the QCL measured reference gases. These were zero air, a dilution series,
two calibration gases and a control standard (Sturm et al. 2012). The raw files keep these records
together with the records of ambient air. Most of the calibration values are between 300 and 550 ppm.
Thus the plausibility limits of EddyPro do not remove them.

## What the script changed

- In each calibration record, the script sets the six QCL gas columns to `-9999`: `12C16O18O`,
  `12C16O2`, `13C16O2`, `CO2_CALIBRATED`, `d13C` and `d18O` (all `_[QCL-ISO]`).
- The script copies all other columns without a change. These are the sonic columns, the LI-7500
  columns and the QCL columns `DATA_SIZE`, `STATUS_CODE` and `STATUS`.
- The script does not remove or add records. Each copy has the same name, the same 3 header rows
  and the same number of records as its original file.

## How the script finds the calibration records

The script uses 1-s medians of the QCL CO2 (`CO2_CALIBRATED`, ppm). It applies two rules:

1. **Zero-air dip.** The QCL CO2 is less than 100 ppm for 3 s or more. The mask starts 15 s before
   the dip and stops 320 s after the start of the dip.
2. **Departure from ambient air.** This rule finds the calibrations that have no dip. Both of these
   conditions must be true:
   - The QCL CO2 is more than 15 ppm from its 30-min running median.
   - The difference between the QCL and the LI-7500 is more than 15 ppm from its 30-min running
     median. The script converts the LI-7500 CO2 to ppm with the sonic temperature and the box
     pressure.

   The rule applies only where the LI-7500 is clean (AGC 62.5 % or less). The mask extends 10 s
   before and after each departure. The script ignores departures that are shorter than 3 s.

## Provenance

| Item | Value |
| --- | --- |
| Source files | `F:\CURRENT\LAE_FP\2008_2_QCL\1-BICO\CH-LAE_2008_2_QCL_BICO-20261221-134837\raw_data_ascii\`, bico run `BICO-20261221-134837` (bico 2.0.5), binaries `2008051617.b52` to `2008061711.b00` |
| Script | `workflow/00_L0_CHECKS/QCL-ISO/01_QCL-ISO_mask_calibration_2008.py` in the repository `dataset_ch-lae_flux_product`, commit `2959894` |
| Date of the run | 21 Dec 2026 |
| Log | Data folder of the flux product, `workflow/00_L0_CHECKS/QCL-ISO/`. `01_QCL-ISO_mask_calibration_2008_files.csv` gives the masked part of each file. `01_QCL-ISO_mask_calibration_2008_intervals.csv` gives each masked interval and its rule. |
| Used by | `F:\CURRENT\LAE_FP\2008_2_QCL\2-FLUXRUN\fluxrunsettings.yaml`, open-lag run `CH-LAE_2008_2_QCL_OPENLAG` |
| Background | Flux product: `PLAN.md`, item 17. Setup of the QCL: `docs/Yearly_Notes.md`, section 2008. |

## Result

| Item | Value |
| --- | --- |
| Files | 145. 24 files have no masked records, 13 of them because they have no QCL values. |
| Records | 55,059,880, of which 5,625,879 are masked (10.2 %) |
| Zero-air dips (rule 1) | 914 dips in 605 hours |
| Departures from ambient air (rule 2) | 216 intervals, 13,013 s in total, longest 393 s |
| Half-hours with masked records | 793. The median masked part is 18.6 %. 20 half-hours have more than 25 % masked. With `max_lack=25`, EddyPro rejects these half-hours and also about 130 half-hours with 24.9 to 25.0 % masked (two zero-air steps per calibration). The final Level-1 run of 23 December 2026 uses `max_lack=30`. |

The calibration interval is not the same in the full period:

- Usually the QCL calibrated once per hour, at minute 0 to 3.
- From 22 to 30 May 2008, the QCL calibrated every 30 min, at minute 0 to 3 and 30 to 33.
- From 5 to 10 June 2008, each calibration has two zero-air steps, 113 s apart. Rule 1 finds both,
  but their masks overlap. Thus the masked time per calibration does not increase.
- From 18 to 22 May 2008, and in some hours after that, the log shows 3 to 8 dips per hour. These
  hours are irregular. Examine them before you use them.
