# QCF: overall quality control flag

The overall quality flag `QCF` combines the test flags of the post-processing chain into one flag
for each record. The chain calculates it after each level. It includes the tests of the earlier
levels, so the flag after Level 3.3 includes all tests.

Notebook: [`05_FPPC_IRGA72_NEE`](notebooks/30_FLUX_POST-PROCESSING_CHAIN/IRGA72/05_FPPC_IRGA72_NEE_2016-2026.09.html),
the tables "result of each Level-2 test" and "result of each Level-3.2 test" and Step 5.

## Flag values

| `QCF` | Meaning | Rule |
|---|---|---|
| 0 | Best quality | No test raised a flag |
| 1 | Good quality | One to three soft flags, no hard flag |
| 2 | Rejected | At least one hard flag, or more than three soft flags |

: Values of the overall quality flag. {#tbl-qcf-values}

Each test gives a record the flag 0 (passed), 1 (soft flag, a warning) or 2 (hard flag, rejected).
Most tests set only hard flags. Two tests set soft flags: the SSITC test (flag 1 from EddyPro) and
the spectral correction factor test (`SCF` from 2 to below 4). The missing-value test rejects a
missing flux, so a missing flux always has `QCF` 2.

The chain keeps the records with `QCF` 0 and 1, by day and by night. The current chain applies this rule to
both gas analysers. For the open-path LI-7500 (`IRGA75`), the notebook is
[`05_FPPC_IRGA75_NEE_OPCO`](notebooks/30_FLUX_POST-PROCESSING_CHAIN/IRGA75/05_FPPC_IRGA75_NEE_OPCO_2004-2017.html).

## Columns

For a flux `<flux>` after level `<level>`, for example `NEE_L3.1` after Level 3.3 in the scenario
`CUT_50`:

| Column | Content |
|---|---|
| `FLAG_L3.3_CUT_50_NEE_L3.1_QCF` | The overall flag: 0, 1 or 2 |
| `NEE_L3.1_L3.3_CUT_50_QCF` | The flux where `QCF` is 0 or 1 |
| `NEE_L3.1_L3.3_CUT_50_QCF0` | The flux where `QCF` is 0 |
| `SUM_L3.3_CUT_50_NEE_L3.1_SOFTFLAGS` | Sum of the soft flags, equal to their number |
| `SUM_L3.3_CUT_50_NEE_L3.1_HARDFLAGS` | Sum of the hard flags, twice their number |
| `SUM_L3.3_CUT_50_NEE_L3.1_FLAGS` | Sum of both |

: Columns of the overall quality flag, for `NEE` after Level 3.3 (`CUT_50`). {#tbl-qcf-columns}

The same columns exist after each level. For `NEE`, the flags are `FLAG_L2_FC_QCF`, `FLAG_L3.1_NEE_QCF`,
`FLAG_L3.2_NEE_L3.1_QCF` and `FLAG_L3.3_<CUT>_NEE_L3.1_QCF`. `LE` and `H` use the same pattern,
and their Level-3.3 columns carry `CUT_NONE`.

## Which columns to use

- **Gap-filled series:** `NEE_L3.1_L3.3_CUT_50_QCF_gfXG` and its scenarios, `LE_L3.1_L3.3_CUT_NONE_QCF_gfXG`,
  `H_L3.1_L3.3_CUT_NONE_QCF_gfXG` (see [Level 4.1](L4.1.md)). They are built from the records with
  `QCF` 0 and 1.
- **Measured values only:** the `_QCF` columns (`QCF` 0 and 1), or the `_QCF0` columns for the
  highest quality.

## Records per flag

The notebooks of the chain give the number of records for each flag value after each level. For
`NEE`, see the notebook linked above. `QCF` 2 includes the records without a measured flux.
