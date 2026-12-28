"""Shared code of the notebooks in this folder: data, colours, captions, test scheme.

Every notebook imports from here, so all of them use the same half-hours, the same units and the same definition of the
error:

    error = LI-7500 flux minus reference flux (umol m-2 s-1)
    negative: the LI-7500 shows too much CO2 uptake; positive: too little
"""

import textwrap
import warnings
from datetime import datetime
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DATADIR = Path(r"F:\Sync\luhk_work\dev-data\datasets-data\dataset_ch-lae_flux_product-data\workflow")
STAGE = DATADIR / '25_L1.1_OPEN-PATH_CORRECTION'
PAIRS_FILE = STAGE / '00_REFERENCE_PAIRS_2005-2017.parquet'   # written by notebook 00
LI7500_FILE = (DATADIR / '30_FLUX_POST-PROCESSING_CHAIN' / 'IRGA75'
               / '01_FPPC_IRGA75_OPEN-PATH_CORRECTION_2004-2017_2019.parquet')
PREC_FILE = DATADIR / '10_METEO' / '30_PRODUCTS' / '08_METEO_PREC_GAPFILLED_2004-2026.09.parquet'

PERIODS = ['2008', '2010-11', '2016-17']          # periods with a good reference
REFERENCE = {'2005': 'QCL-L', '2008': 'QCL', '2010-11': 'ISOFLUX LI-7200', '2016-17': 'LI-7200'}
C = {'2005': '#898781', '2008': '#257de0', '2010-11': '#f47230', '2016-17': '#00b894'}   # colour of each period

# colour of each correction (the others are drawn in grey)
C_CORR = {'NONE': '#777777', 'TREE': '#7b52c7', 'HLINE': '#d6336c', 'HEAD': '#a07800'}

# The fit never contains the tested period. 2008 is short and has no winter, so it is only a test.
FIT_ON = {'2008': ['2010-11', '2016-17'], '2010-11': ['2016-17'], '2016-17': ['2010-11']}

UMOL_TO_GC = 12.011e-6 * 1800                     # umol m-2 s-1 over a half-hour -> gC m-2
UMOL_TO_GC_YEAR = 12.011e-6 * 86400 * 365.25      # mean flux in umol m-2 s-1 -> gC m-2 per year
DAY_SW_IN = 12                                    # W m-2, day above this value
AGC_RANGE = (40, 65)                              # %, LI-7500 window clean, as in the flux chain
# Blocks for the 95 % interval (days). The error stays similar for several days, so half-hours are not independent.
BLOCK_DAYS = {'2005': 1, '2008': 1, '2010-11': 14, '2016-17': 14}
N_BOOT, SEED = 2000, 42

START = datetime.now()

plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.dpi': 90,
                     'axes.titlesize': 11, 'axes.titlelocation': 'left'})


# --- data ----------------------------------------------------------------------------------------

def load_pairs(periods=PERIODS):
    """Return the half-hours that both analysers measured and that pass all filters (notebook 00)."""
    q = pd.read_parquet(PAIRS_FILE)
    return q[q['USE'] & q['PERIOD'].isin(periods)].copy()


# Name in the LI-7500 file -> name in opco
OPCO_COLS = {'FC': 'fc', 'FC_SSITC_TEST': 'qc', 'H': 'h', 'USTAR': 'ustar', 'WS': 'u', 'CO2_MOLAR_DENSITY': 'rho_c',
             'H2O_MOLAR_DENSITY': 'rho_v', 'PA_EP': 'p', 'AIR_DENSITY': 'rho_a', 'AIR_CP': 'cp',
             'TA_T1_47_1_HOMOGENIZED_gfXG': 'ta', 'SW_IN_T1_47_1_gfXG': 'sw_in', 'LW_IN_T1_47_1': 'lw_in',
             'VPD_T1_47_1_HOMOGENIZED': 'vpd', 'RH_T1_47_1_HOMOGENIZED': 'rh', 'CUSTOM_AGC_IRGA75_MEAN': 'agc'}


def load_record():
    """Return the whole LI-7500 record (2004-2017, 2019) with the column names and units of opco."""
    r = pd.read_parquet(LI7500_FILE, columns=list(OPCO_COLS)).rename(columns=OPCO_COLS)
    r['p'] *= 1000                                # kPa -> Pa
    r['ok'] = r.pop('agc').between(*AGC_RANGE)
    r['prec'] = pd.read_parquet(PREC_FILE)['PREC_TOT_T1_47_1'].reindex(r.index)
    return r


# --- corrections ---------------------------------------------------------------------------------

def fit(name, record, pairs, periods, **settings):
    """Fit the correction `name` of opco on the pairs of `periods` and return it.

    A correction that needs no reference ignores the pairs.
    """
    from opco.corrections import NO_REFERENCE, get_correction
    corr = get_correction(name, **settings)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        if corr.name in NO_REFERENCE and not corr.humid:
            return corr.fit(record)
        return corr.fit(record, pairs.loc[pairs['PERIOD'].isin(periods), 'ERROR'].reindex(record.index))


def error_left(name, record, pairs, fallback=None, **settings):
    """Return the error that is left in each pair after the correction `name`, fitted without the tested period.

    fallback: name of a second correction for half-hours in which the first one has a missing input.
    """
    left = pd.Series(np.nan, index=pairs.index, name=name)
    if name == 'NONE':
        return pairs['ERROR'].rename(name)
    for test, train in FIT_ON.items():
        rows = pairs.index[pairs['PERIOD'] == test]
        if not len(rows):
            continue
        other = fit(fallback, record, pairs, train) if fallback else None
        corr = fit(name, record, pairs, train, **settings)
        # TREE and SCOP need the whole record; the others give the same result with it
        left[rows] = pairs.loc[rows, 'ERROR'] - corr.predict(record, fallback=other)['bias'].reindex(rows)
    return left


# --- statistics ----------------------------------------------------------------------------------

def mean_ci(x, days):
    """Return the mean of x and its 95 % interval, from a bootstrap of blocks of `days` days."""
    x = x.dropna()
    block = (x.index.normalize() - x.index[0].normalize()).days // days
    g = x.groupby(block).agg(['sum', 'count']).to_numpy(float)
    i = np.random.default_rng(SEED).integers(0, len(g), (N_BOOT, len(g)))
    s = g[i].sum(axis=1)
    return x.mean(), *np.quantile(s[:, 0] / s[:, 1], [0.025, 0.975])


def class_means(d, col, bins, values, n_min=25):
    """Return the mean of `values` (a list of columns) in classes of `col`; classes below n_min half-hours are left out."""
    g = d.groupby(pd.cut(d[col], bins, right=False), observed=True)
    m = g[values].mean().assign(x=g[col].mean(), n=g.size())
    return m[m['n'] >= n_min]


# --- plots and tables ----------------------------------------------------------------------------

def save_docs(fig, name):
    """Write the figure to docs/images/ for a docs page. Call before figcap, so the caption is not in the file."""
    folder = Path(__file__).resolve().parents[2] / 'docs' / 'images'
    if folder.is_dir():
        fig.savefig(folder / f'{name}.png', dpi=130)
        print(f"written: docs/images/{name}.png")


def figcap(fig, text, width=150):
    """Place a caption under a figure drawn with a layout engine. Call after the last axes."""
    width = min(width, max(40, int(14.5 * fig.get_size_inches()[0])))
    fig.supxlabel(textwrap.fill(f"Figure - {text}", width), fontsize=9.5, ha='left', x=0.005)


def tabcap(text, width=110):
    """Print a table caption, above the table it belongs to."""
    print(textwrap.fill(f"Table - {text}", width) + "\n")


def side_labels(ax, axis='y'):
    """Write on a panel what a negative and a positive error mean. axis: the axis that shows the error."""
    kw = dict(transform=ax.transAxes, fontsize=9.5, color='0.35', style='italic')
    if axis == 'y':
        ax.text(0.02, 0.98, '▲ too little uptake', va='top', **kw)
        ax.text(0.02, 0.02, '▼ too much uptake', va='bottom', **kw)
    else:
        ax.text(0.0, 1.01, '◄ too much uptake', va='bottom', **kw)
        ax.text(1.0, 1.01, 'too little uptake ►', va='bottom', ha='right', **kw)


def zero_line(ax, axis='y'):
    """Draw the line of no error and a light grid."""
    (ax.axhline if axis == 'y' else ax.axvline)(0, color='0.2', lw=1.2)
    ax.grid(axis=axis, color='0.92')
    ax.set_axisbelow(True)


def short_dates(ax):
    """Write the dates of the x-axis in a short form."""
    loc = mdates.AutoDateLocator(minticks=5, maxticks=12)
    ax.xaxis.set_major_locator(loc)
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(loc))


def signed(x, digits=1):
    """Return the number as text with its sign, and zero without a sign."""
    s = f"{x:+.{digits}f}"
    return s[1:] if float(s) == 0 else s.replace('-', '−')


def check(now, expected, tol=0.02):
    """Compare the results of this run with the numbers in the text at the top; stop if they differ."""
    now = {k: round(float(v), 2) for k, v in now.items()}
    print(now)
    for k, v in expected.items():
        assert abs(now[k] - v) <= tol, f"{k}: {now[k]}, the text at the top is based on {v}"
    print("The results agree with the text at the top." if expected else "No expected results yet.")
    s = int((datetime.now() - START).total_seconds())
    print(f"Last run: {START:%Y-%m-%d %H:%M}, runtime {s // 60:02d}:{s % 60:02d} (mm:ss)")
