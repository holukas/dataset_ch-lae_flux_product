# dataset_ch-lae_flux_product

Methods documentation and processing notebooks for the **CH-LAE flux product**,
the PI dataset of the mixed forest station
[CH-LAE (Lägeren)](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/).
The site is part of [Swiss FluxNet](https://www.swissfluxnet.ethz.ch/), operated
by the [Grassland Sciences Group, ETH Zurich](https://gl.ethz.ch/).

**Published site: <https://holukas.github.io/dataset_ch-lae_flux_product/>**

**Author**: [Lukas Hörtnagl](https://gl.ethz.ch/people/person-detail.lukas.html)

> **FP2026.1 (2016-2026.09) was released on 27 October 2026** and is available on
> request. The fluxes of the open-path LI-7500 for 2004-2015 are under
> investigation and not released.

## Scope

The dataset comprises ecosystem fluxes measured by the eddy covariance method
(CO<sub>2</sub>, H<sub>2</sub>O, H) and meteorological data for 2004 to
September 2026. `FP2026.1` (2016-2026.09, the
enclosed-path LI-7200 era) is released. The current processing extends the flux
record back to 2004 with the open-path LI-7500; these fluxes are under
investigation and not released.

The meteorological part currently comprises thirteen products: the four radiation
components (`SW_IN`, `SW_OUT`, `LW_IN`, `LW_OUT`), `PPFD_IN`, `TA`, `RH`, `VPD`,
`PA` and `PREC` at the 47 m tower level, and at the forest floor the soil heat
flux `G` (three plates), soil water content at five depths and soil temperature
at seven. Each product is one file per variable, carrying its values and a
provenance flag that states, half hour by half hour, whether a value was
measured, corrected, reconstructed or modelled. A final merge step joins them
into one wide table and writes a description of that table beside it, so a
recipient of the data folder can read what they have without finding this
website first.

This repository holds the **methods narrative and the notebooks that produce the
product**. The flux computation itself (EddyPro) and the meteo screening runs
happen in a separate offline pipeline; what is documented here is how their
output is checked, corrected, merged and exported.

## Layout

| Path | Contents |
| --- | --- |
| [`docs/`](docs/) | The reader-facing [Quarto website](https://holukas.github.io/dataset_ch-lae_flux_product/): narrative pages, per-variable meteo pages, the data-dashboards page, the flux-processing-chain levels, instrumentation and site info. Single config file [`docs/_quarto.yml`](docs/_quarto.yml). |
| [`workflow/`](workflow/) | The working notebooks and scripts, by numbered stage. Research scratch space, rendered onto the site as a notebook appendix but not part of the curated narrative. |
| `workflow/_archive/`, `workflow/_templates/` | Reserved: dead or experimental work (mirroring the stage layout), and reusable notebook templates. Both are excluded from the site build. |

### Workflow stages

| Stage | Purpose |
| --- | --- |
| `00_L0_CHECKS/` | Level-0 preliminary flux calculation: merge the EddyPro per-setup-period runs, then check fluxes, wind direction and time lags per instrument. |
| `10_METEO/` | Meteo, in three substages — `10_REFERENCE/` (MeteoSwiss and NABEL reference series), `20_SCREENING/` (per-variable, per-sensor stepwise screening), `30_PRODUCTS/` (thirteen product notebooks `01`–`13`, one per variable, joined by `99` into the merged file and its information file) — plus `40_EXPORTS/` (the EddyPro biomet file). |
| `20_L1_FLUXES/` | Merge the Level-1 EddyPro runs, one notebook per system: `96` QCL (2005 and 2008) and `97` ISOFLUX LI-7200 (2010-2011), both only references; `98` `IRGA75`; `99` `IRGA72`. |
| `30_FLUX_POST-PROCESSING_CHAIN/` | The flux post-processing per instrument. `IRGA72/`: the chain input (`00`, Level-1 fluxes and meteo), `NEE`, `LE` with `ET`, and `H` (`05`, `25`, `35`), merged by `99`; the input of the FP2026.1 u\* threshold detection in `USTAR_DETECTION_2016-2024/`. `IRGA75/`: the same chain for the open-path LI-7500, with the open-path correction (`01`) after the input (`00`), its checks, and the FP2026.1 detection input in `USTAR_DETECTION_2005-2019/`. At the stage level, `99_FPPC_MERGED` joins both analysers into one record and `USTAR_THRESHOLD_DETECTION` detects the current u\* thresholds. |
| `80_FINALIZE/` | Collects the Level-1 fluxes, the meteo of `10_METEO/30_PRODUCTS/99` and the flux post-processing into one file (`10`), from which the release datasets are cut (`20`: FP2026.1). |
| `90_OVERVIEW/` | Dataset-wide overview notebooks, and the two generators for the standalone HTML products: 23 meteo dashboards, one per variable or soil depth, and the calendar explorer. |

Stages that process both analysers split into `IRGA72/` and `IRGA75/`
subfolders, except `20_L1_FLUXES/`.

### Data files live outside this repository

Only code, prose and figures are tracked here. The data the notebooks read and
write is too heavy for git and lives in an untracked folder:

```
F:\Sync\luhk_work\dev-data\datasets-data\dataset_ch-lae_flux_product-data\workflow\
```

That tree is **mirrored 1:1** with `workflow/`: same stage folders, same
instrument subfolders, and a data file carries the same numeric prefix and
relative path as the notebook that produces it. Figures stay in the repo
(`docs/images/` for published figures, a `figures/` subfolder under the relevant
stage for working plots); only `*.parquet`, `*.csv` and `*.pkl` go to the
external folder, along with the raw inputs (`0_data/`) and the `tests/` outputs.

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12–3.13. The environment
also vendors Quarto (as the `quarto-cli` dev dependency), so no separate Quarto
installation is needed.

```bash
uv sync
```

Note that [`diive`](https://github.com/holukas/diive) is declared as an editable
path dependency at `../../diive`, so a sibling checkout of that repository must
exist next to this one. Some notebooks additionally read the InfluxDB database
through `diive`'s `InfluxIO`.

## Building the site

Three PowerShell wrappers at the repo root drive the build; they exist so the
step order does not have to be remembered.

```bash
./preview_fast.ps1
```

Live-reload dev server for the narrative pages only — no notebooks, so
`/notebooks/` links will not resolve. This is the fast editing loop.

```bash
./preview_full.ps1
```

Full local build (website **and** notebooks) served over real HTTP, so search
and the notebook pages work. The check to run before deploying.

```bash
./deploy.ps1
```

The single deploy entry point: stages the notebooks, renders the site, clears
the staging, builds the dashboards, and publishes `docs/_build/html` to the
`gh-pages` branch with `ghp-import`. `-Preview` builds and serves,
`-NoPublish` builds only, `-NoDashboards` skips the dashboard and calendar
steps. `-Pdf` also renders the PDF of the documentation; it is off by default
since 18 Dec 2026 (see step 4 of `deploy.ps1`). It touches only `gh-pages`, never the source branch or working tree.

Under the wrappers the manual sequence is, in this order:

```bash
uv run python build_notebooks.py && uv run quarto render docs && uv run python build_notebooks.py --clean
```

`build_notebooks.py` is a **staging** step, not a converter: it copies the real
notebooks into `docs/notebooks/` (gitignored build inputs), disables execution
for that folder so Quarto shows the committed outputs and never runs a cell, and
generates the notebook index page: one table per workflow folder, giving each
notebook's number, title and file name. Rendering therefore gives the notebooks
the site theme, search, anchored headers and a table of contents, exactly like
the narrative pages.

## Helper scripts

| Script | Purpose |
| --- | --- |
| [`build_notebooks.py`](build_notebooks.py) | Stage `workflow/**/*.ipynb` into `docs/notebooks/` for the Quarto render; `--clean` removes the staging. |
| [`build_fieldbook_md.py`](build_fieldbook_md.py) | Render the GIN fieldbook export as one readable, redacted markdown file. Writes beside the export in the information folder of the site, never into this repository. |
| [`check_no_names.py`](check_no_names.py) | Fail if any name from the fieldbook redaction map appears anywhere in the repository. Run before publishing. |

## Conventions

The bulk of the conventions are scoped to one part of the tree and live in a
`CLAUDE.md` beside the work rather than in one long document:

- [`CLAUDE.md`](CLAUDE.md) — repository-wide rules, layout and writing register.
- [`workflow/00_L0_CHECKS/CLAUDE.md`](workflow/00_L0_CHECKS/CLAUDE.md) — the
  Level-0 checks, the EddyPro per-setup-period runs, and the EC setup table.
- [`workflow/10_METEO/CLAUDE.md`](workflow/10_METEO/CLAUDE.md) — the meteo stage,
  the GIN fieldbook and its redaction rules, the logger programs, and the
  structure of a product notebook.
- `.claude/rules/docs.md` — the Quarto website: build mechanics, notebook
  staging, markup conventions, and how the pages are organized. (It lives there
  rather than under `docs/` because Quarto would render it onto the public
  website.) The `.claude/` folder is not part of this repository: it is kept in
  the external data folder and linked in locally.

Two rules are worth stating up front, because both are enforced:

- **No real person's name goes into this repository.** The GIN fieldbook and the
  logger programs are personnel records and these notebooks render to a public
  website, so quoted strings are redacted through `redact_people()`, and names
  in prose and code comments count too. `check_no_names.py` scans the repository
  and exits non-zero. Published credit — acknowledgements, citations, photo
  credits, the author byline — is deliberate and exempt.
- **Filenames** carry no spaces. `+` is allowed (e.g. `2017_1+2` for a run over
  two setup periods); existing `_and_` names stay as they are.

## Licence

[GNU General Public License v3.0](LICENSE).
