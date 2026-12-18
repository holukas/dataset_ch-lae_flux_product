"""Mask the hourly calibration of the QCL in copies of the converted raw files of 2008.

The isotope QCL (bico data block QCL-ISO) measured beside the LI-7500 from 16 May to 17 June 2008.
Its record also holds its calibration: once per hour, for about 5 min, the analyser measured zero air,
a dilution series, two calibration gases and a control standard (Sturm et al. 2012). Most of these
values are between 300 and 550 ppm, so EddyPro cannot remove them with its plausibility limits.

This script writes copies of the converted 20 Hz files. In the copies, the QCL gas columns of the
calibration records are -9999. All other fields are copied byte for byte, and no record is removed.
The original files are not changed.

A record is masked if one of two rules finds it (rules on 1-s medians of the QCL CO2):

1. Zero-air dip: CO2 below 100 ppm for at least 3 s. The calibration starts with zero air and lasts
   about 300 s from the dip (median profile of 605 hours). Masked: 15 s before to 320 s after the
   start of the dip.
2. Departure from the ambient air: the QCL departs by more than 15 ppm from its own 30-min running
   median, and the difference QCL - LI-7500 (LI-7500 molar density converted to a mole fraction with
   the sonic temperature and the box pressure) departs by more than 15 ppm from its 30-min running
   median. Both must hold, so a change of the ambient CO2 or a fault of the LI-7500 does not mask
   the QCL. Applied only where the LI-7500 is clean (AGC at most 62.5 %). This finds calibrations
   without a dip. Masked with 10 s on each side; runs shorter than 3 s are ignored.

Usage:

    python 01_QCL-ISO_mask_calibration_2008.py SRC DST [--log LOGDIR]

SRC is a folder with the converted files (CH-LAE_yyyymmddHHMM.csv or .csv.gz, 3 header rows). DST
must not exist or be empty. LOGDIR gets the list of masked intervals and a summary per file. Files of
the bico conversion before 18 Dec 2026 (columns [QCL-L2], CO2 x 1e4) are also read.
"""
import argparse
import gzip
from pathlib import Path

import numpy as np
import pandas as pd

FS = 20                      # Hz
MISSING = '-9999'
DIP_PPM = 100.0              # rule 1: zero air
DIP_MIN_S = 3
DIP_BEFORE_S = 15
DIP_AFTER_S = 320
DEV_PPM = 15.0               # rule 2: departure from the LI-7500
DEV_WINDOW_S = 1800
DEV_PAD_S = 10
DEV_MIN_S = 3
AGC_MAX = 62.5             # %, LI-7500 clean
R = 8.314462618

QCL_GASES = ['12C16O18O', '12C16O2', '13C16O2', 'CO2_CALIBRATED', 'd13C', 'd18O']


def open_text(path, mode='rt'):
    return gzip.open(path, mode, encoding='utf-8', newline='') if path.suffix == '.gz' \
        else open(path, mode, encoding='utf-8', newline='')


def find_columns(names):
    """Column indices of the QCL gases, the QCL CO2 and its factor to ppm, and the LI-7500 inputs."""
    block = 'QCL-ISO' if any(n.endswith('[QCL-ISO]') for n in names) else 'QCL-L2'
    gas_idx = [names.index(f'{g}_[{block}]') for g in QCL_GASES]
    co2_idx = names.index(f'CO2_CALIBRATED_[{block}]')
    return dict(block=block, gas_idx=gas_idx, co2_idx=co2_idx,
                c75_idx=names.index('CO2_CONC_[IRGA75-A]'),
                ts_idx=names.index('T_SONIC_[HS50-B]'),
                p_idx=names.index('PRESS_BOX_[IRGA75-A]'),
                agc_idx=names.index('AGC_[IRGA75-A]'))


def runs(mask):
    """Start and end (exclusive) of each run of True."""
    d = np.diff(np.r_[0, mask.astype(int), 0])
    return np.flatnonzero(d == 1), np.flatnonzero(d == -1)


def calibration_mask(co2, c75_ppm, agc):
    """Boolean mask per record, and the masked intervals (start, end in records, rule)."""
    n = len(co2)
    nsec = n // FS + 1
    sec = np.arange(n) // FS
    s = pd.Series(co2).groupby(sec).median().reindex(range(nsec))
    s75 = pd.Series(c75_ppm).groupby(sec).median().reindex(range(nsec))
    sagc = pd.Series(agc).groupby(sec).max().reindex(range(nsec))
    sec_mask = np.zeros(nsec, bool)
    intervals = []

    # Rule 1: zero-air dips
    for a, b in zip(*runs((s < DIP_PPM).values)):
        if b - a >= DIP_MIN_S:
            lo, hi = max(0, a - DIP_BEFORE_S), min(nsec, a + DIP_AFTER_S)
            sec_mask[lo:hi] = True
            intervals.append((lo, hi, 'zero-air dip'))

    # Rule 2: departure from the ambient air, seen against the QCL itself and against a clean LI-7500
    free = pd.Series(~sec_mask)
    roll = dict(window=DEV_WINDOW_S, center=True, min_periods=DEV_WINDOW_S // 4)
    q = s.where(free)
    dev_self = (q - q.rolling(**roll).median()).abs() > DEV_PPM
    d = (s - s75).where(free)
    dev_li = (d - d.rolling(**roll).median()).abs() > DEV_PPM
    dev = (dev_self & dev_li & (sagc <= AGC_MAX)).values
    for a, b in zip(*runs(dev)):
        if b - a >= DEV_MIN_S:
            lo, hi = max(0, a - DEV_PAD_S), min(nsec, b + DEV_PAD_S)
            sec_mask[lo:hi] = True
            intervals.append((lo, hi, 'departure from ambient air'))

    return sec_mask[sec], intervals


def process(src, dst):
    with open_text(src) as fh:
        lines = fh.read().split('\n')
    if lines and lines[-1] == '':
        lines = lines[:-1]
    header, data = lines[:3], lines[3:]
    names = header[0].rstrip('\r').split(',')
    cols = find_columns(names)
    fields = [ln.rstrip('\r').split(',') for ln in data]

    def num(i):
        v = pd.to_numeric(pd.Series([f[i] if i < len(f) else '' for f in fields]), errors='coerce')
        return v.where(v > -9990).values

    co2 = num(cols['co2_idx'])
    if np.nanmedian(co2) > 1e5:           # conversion before 18 Dec 2026: raw integers
        co2 = co2 * 1e-4
    co2 = np.where((co2 > 0) & (co2 < 20000), co2, np.nan)
    c75, ts, p = num(cols['c75_idx']), num(cols['ts_idx']), num(cols['p_idx'])
    c75_ppm = c75 / (p * 100 / (R * ts)) * 1e3            # mmol m-3 / mol m-3 -> umol mol-1
    c75_ppm = np.where((c75 > 10) & (c75 < 25) & (p > 800), c75_ppm, np.nan)

    mask, intervals = calibration_mask(co2, c75_ppm, num(cols["agc_idx"]))
    out = []
    for f, m, ln in zip(fields, mask, data):
        if m:
            for i in cols['gas_idx']:
                if i < len(f):
                    f[i] = MISSING
            out.append(','.join(f) + ('\r' if ln.endswith('\r') else ''))
        else:
            out.append(ln)
    with open_text(dst, 'wt') as fh:
        fh.write('\n'.join(header + out) + '\n')
    return mask, intervals


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('src', type=Path)
    ap.add_argument('dst', type=Path)
    ap.add_argument('--log', type=Path, help='folder for the list of masked intervals and the file summary')
    a = ap.parse_args()
    if a.src.resolve() == a.dst.resolve():
        raise SystemExit('DST must differ from SRC: the original files are not changed')
    if a.dst.exists() and any(a.dst.iterdir()):
        raise SystemExit(f'DST is not empty: {a.dst}')
    a.dst.mkdir(parents=True, exist_ok=True)

    files = sorted(list(a.src.glob('CH-LAE_*.csv')) + list(a.src.glob('CH-LAE_*.csv.gz')))
    summary, rows = [], []
    for f in files:
        t0 = pd.to_datetime(f.name[7:19], format='%Y%m%d%H%M')
        mask, intervals = process(f, a.dst / f.name)
        half = pd.Series(mask).groupby(np.arange(len(mask)) // (1800 * FS)).mean()
        summary.append(dict(file=f.name, records=len(mask), masked=int(mask.sum()),
                            masked_pct=round(100 * mask.mean(), 2), max_halfhour_pct=round(100 * half.max(), 1)))
        for lo, hi, rule in intervals:
            rows.append(dict(file=f.name, start=t0 + pd.Timedelta(seconds=int(lo)),
                             end=t0 + pd.Timedelta(seconds=int(hi)), seconds=int(hi - lo), rule=rule))
        print(f'{f.name}: {100 * mask.mean():5.2f} % masked, {len(intervals)} intervals')
    if a.log:
        a.log.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(summary).to_csv(a.log / '01_QCL-ISO_mask_calibration_2008_files.csv', index=False)
        pd.DataFrame(rows).to_csv(a.log / '01_QCL-ISO_mask_calibration_2008_intervals.csv', index=False)
    print(f'{len(files)} files written to {a.dst}')


if __name__ == '__main__':
    main()
