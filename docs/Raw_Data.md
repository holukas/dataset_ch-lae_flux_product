# Raw Data: Eddy Covariance

The raw eddy covariance data are not part of FP2026.1. This page describes the data that the
fluxes were calculated from.

## Measurement

- **Height and rate.** The sonic anemometer and the gas analysers are mounted at 47 m on the tower.
  They are sampled at 20 Hz. The sonic orientation is 209° (see [Level 0](L0.md)).
- **Gas analysers.**
  - `IRGA72`, the enclosed-path LI-7200, from 11 January 2016. The fluxes in FP2026.1 are
    calculated from this analyser.
  - `IRGA75`, the open-path LI-7500, from 30 March 2004 to 12 December 2017, and from 17 January
    to 20 March 2019 as a stand-in for the defective LI-7200. Its fluxes are not part of FP2026.1.
    In the [current processing](Current_Processing.md), which is not released, they form the flux
    record of 2004 to 2015.

  Both analysers measured in parallel from 11 January 2016 to 12 December 2017. [Instrumentation](Instrumentation.md)
  lists the models, serial numbers and exchanges of all instruments.

## Files

The raw data are stored as binary files. Each file typically covers 6 hours. The file name gives the
start of the file: `2013070615.b02` starts on 6 July 2013 at 15:00.

Each change of hardware or configuration starts a new **setup period**, labelled by year and
number (`2016_2`). The setup table on
[Yearly Notes](Yearly_Notes.md) lists every setup period with its first and last raw file, its
instruments and their separations. The
[SwissFluxNet page on the raw binary format](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/)
explains the numbered notes of the setup table.

## Conversion to ASCII

[bico](https://github.com/holukas/bico) converts the binary files to ASCII before the flux
calculation. Two problems of the raw data concern this step:

- **Wrong calibration gas.** All `IRGA72` CO2 concentrations from 14 December 2017 to
  15 March 2019 were calibrated against the wrong reference gas. They are multiplied by 0.974
  during the conversion. As a result, every flux calculated from them is corrected.
- **File names in July 2013.** The names of the files from `2013070615.b02` to `2013071214.b00`
  give a start time that is 7 hours late. Renaming the converted files would correct this before
  the flux calculation. The current `IRGA75` run of 2013 used the original names. Its fluxes are therefore
  moved back by 7 hours afterwards, in the input notebook of the flux post-processing chain (see
  [Yearly Notes, 2013](Yearly_Notes.md#shifted-timestamps-in-july-2013)). This affects only the
  `IRGA75` record.

## Known limitations

- **No fluxes from 13 December 2021 to 7 February 2022.** The raw data of setup periods `2021_2`
  and `2022_1` were logged in an unknown format. The conversion fails on an unrecognised
  analyser record. The data may be corrupted.
