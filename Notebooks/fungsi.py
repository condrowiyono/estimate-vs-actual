"""Fungsi bersama untuk semua notebook: pembacaan dataset, statistik, uji permutasi, dan bantuan gambar."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter
from scipy import stats
from statsmodels.stats.proportion import proportion_confint

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'Dataset'
SEED = 20261204
N_PERM = 10_000
ALPHA = 0.05
GRP = {'satu': 'satu situs', 'lintas': 'lintas situs'}
KEL = ['satu situs', 'lintas situs']
COL = {'satu situs': '#257de0', 'lintas situs': '#f47230'}
KP = ['2', '3', '4', '5-6', '7+']                       # kelas jumlah assignee
KE = ['≤ 5', '> 5–13', '> 13–34', '> 34']               # kelas ukuran estimasi (orang-hari)

dk = lambda x, nd=3: f'{x:.{nd}f}'.replace('.', ',')
koma = FuncFormatter(lambda x, pos=None: f'{x:g}'.replace('.', ','))
pd.set_option('display.width', 250)
pd.set_option('display.max_columns', 40)
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.edgecolor': '#606060', 'grid.color': '#e5e5e5', 'grid.linewidth': .6})


# ---- pembacaan dataset -------------------------------------------------------------------------------------------
def _baca(folder):
    return pd.concat([pd.read_csv(f, na_values='NULL') for f in sorted((DATA / folder).glob('*.csv'))],
                     ignore_index=True)


def baca_penyaringan():
    """Satu baris per proyek sampai 2026/Q2, dengan kriteria S1-S2 dan angka untuk S3-S5."""
    return pd.read_csv(DATA / 'Penyaringan sampel/proyek.csv', na_values='NULL')


def baca_sampel():
    """Sampel (lolos S1-S5), satu baris per proyek, dalam urutan asli (kolom Urutan).

    Urutan baris menentukan pengacakan uji permutasi, jadi jangan diubah bila angka p harus sama persis.
    """
    U = _baca('P1 dan P2').sort_values('Urutan').reset_index(drop=True)
    U = U.rename(columns={'Kode_Proyek': 'proyek', 'Tim': 'tim', 'Triwulan': 'cycle', 'Kelompok': 'kel',
                          'Jumlah_Assignee': 'n_people', 'Estimasi': 'est', 'Realisasi': 'act',
                          'Realisasi_Tidak_Diubah': 'fixed'})
    U['grp'] = U['kel'].map({v: k for k, v in GRP.items()})
    U['ratio'] = U['act'] / U['est']
    return U


def baca_epic():
    """Satu baris per Epic proyek sampel, dengan estimasi Dev dan QA saat mulai dan akhir."""
    return _baca('Estimasi ulang Epic')


def kelas(U):
    """Tambahkan kelas jumlah assignee (kp) dan kelas ukuran estimasi (ke)."""
    return U.assign(kp=pd.cut(U['n_people'], [1, 2, 3, 4, 6, np.inf], labels=KP),
                    ke=pd.cut(U['est'], [0, 5, 13, 34, np.inf], labels=KE))


# ---- statistik ---------------------------------------------------------------------------------------------------
def spearman(x, y):
    if len(x) < 3 or np.ptp(x) == 0 or np.ptp(y) == 0:
        return np.nan
    return stats.spearmanr(x, y).statistic


def cohen(r):
    a = abs(r)
    return 'diabaikan' if a < .1 else 'rendah' if a < .3 else 'sedang' if a < .5 else 'kuat'


def wilson(k, n):
    lo, hi = proportion_confint(k, n, method='wilson')
    return f'{k / n:.1%} [{lo:.1%}, {hi:.1%}]'


def iqr(s, nd=1):
    q1, m, q3 = s.quantile([.25, .5, .75])
    return f'{m:.{nd}f} ({q1:.{nd}f}-{q3:.{nd}f})'


def perm_test(df, stat, n=N_PERM, seed=SEED):
    """Uji permutasi di dalam tim (Ernst, 2004): label satu/lintas diacak hanya di dalam setiap nilai kolom tim."""
    lab = df['grp'].to_numpy()
    obs = stat(df, lab)
    idx = [np.flatnonzero(df['tim'].to_numpy() == t) for t in df['tim'].unique()]
    rng = np.random.default_rng(seed)
    null = np.empty(n)
    for i in range(n):
        new = lab.copy()
        for ix in idx:
            new[ix] = rng.permutation(lab[ix])
        null[i] = stat(df, new)
    return obs, float(np.mean(np.abs(null) >= abs(obs) - 1e-12)), null


def d_rho(df, lab):
    """P1: rho satu situs dikurangi rho lintas situs (positif searah P1)."""
    s, l = df[lab == 'satu'], df[lab == 'lintas']
    return spearman(s['est'], s['act']) - spearman(l['est'], l['act'])


def d_med(df, lab):
    """P2: median rasio lintas situs dikurangi median rasio satu situs (positif searah P2)."""
    return df.loc[lab == 'lintas', 'ratio'].median() - df.loc[lab == 'satu', 'ratio'].median()


def verdict(delta, p, k, n):
    """Aturan keputusan: selisih searah dan p < 0,05 -> Didukung."""
    if delta > 0 and p < ALPHA:
        return 'Didukung'
    if delta > 0 and k > n / 2:
        return 'Indikasi'
    return 'Tidak didukung'


def team_dir(df):
    """P2: tim dengan proyek pada kedua kelompok; searah bila median lintas > median satu."""
    inf = df.groupby('tim')['grp'].nunique()
    inf = inf[inf == 2].index
    k = sum(df[(df.tim == t) & (df.grp == 'lintas')]['ratio'].median()
            > df[(df.tim == t) & (df.grp == 'satu')]['ratio'].median() for t in inf)
    return k, len(inf)


def p1_dir(df):
    """P1: tim dengan sedikitnya tiga proyek pada setiap kelompok; searah bila rho satu > rho lintas."""
    d = []
    for t, g in df.groupby('tim'):
        s, l = g[g.grp == 'satu'], g[g.grp == 'lintas']
        if len(s) >= 3 and len(l) >= 3:
            x = spearman(s['est'], s['act']) - spearman(l['est'], l['act'])
            if not np.isnan(x):
                d.append(x > 0)
    return sum(d), len(d)


def arah(m):
    return 'estimasi terlalu rendah' if m > 1 else 'estimasi terlalu tinggi' if m < 1 else 'tepat'


# ---- gambar ------------------------------------------------------------------------------------------------------
def sumbu_log(ax, axis, ticks):
    a = ax.xaxis if axis == 'x' else ax.yaxis
    a.set_major_locator(FixedLocator(ticks))
    a.set_major_formatter(koma)
    a.set_minor_formatter(NullFormatter())


def legenda(fig, n=3, ideal='garis ideal'):
    h = [plt.Line2D([], [], ls='', marker='o', ms=6, color=COL[k], label=k) for k in KEL]
    h.append(plt.Line2D([], [], color='#404040', lw=.9, ls='--', label=ideal))
    fig.legend(handles=h, loc='upper center', ncol=n, frameon=False, fontsize=8, bbox_to_anchor=(.5, 1.02))
