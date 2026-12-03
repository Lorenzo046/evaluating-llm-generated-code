#!/usr/bin/env python
"""Analisi per il capitolo 4: tabelle Markdown, figure PDF e analysis/risultati.md con tutti i numeri.

  python analyze.py            # legge le run e le annotazioni finali, scrive analysis/

Solo numeri, nessuna interpretazione. Per ogni test: statistica, p-value (corretto dove indicato) ed effetto.
Configurazioni: qwen, codellama e deepseek one-shot (main01, cweval01) e qwen iterativo con Aider
(iter01, cweval-iter01). Etichette dei fallimenti: quelle finali dei fogli di annotazione (dopo la
riconciliazione), codebook v1.3. I file sorgente non vengono modificati.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import sys
import warnings
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import scipy.stats as st  # noqa: E402
import statsmodels.formula.api as smf  # noqa: E402
from openpyxl import load_workbook  # noqa: E402
from statsmodels.stats.contingency_tables import cochrans_q  # noqa: E402
from statsmodels.stats.multitest import multipletests  # noqa: E402
from statsmodels.stats.outliers_influence import variance_inflation_factor  # noqa: E402
from statsmodels.stats.proportion import proportion_confint  # noqa: E402

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import annotate  # noqa: E402
from pilot import cweval, manifest, static_metrics  # noqa: E402

OUT = ROOT / "analysis"
TAB = OUT / "tabelle"
FIG = OUT / "figure"
SEED = 2026
N_PERM = 100_000

# (etichetta, run HumanEval+, modello nella run, run CWEval, modello nella run CWEval)
CONFIGS = [
    ("qwen one-shot", "main01", "qwen2.5-coder:7b-instruct", "cweval01", "qwen2.5-coder:7b-instruct"),
    ("codellama one-shot", "main01", "codellama:7b-instruct-q4_K_M", "cweval01", "codellama:7b-instruct-q4_K_M"),
    ("deepseek one-shot", "main01", "deepseek-coder:6.7b-instruct-q4_K_M", "cweval01",
     "deepseek-coder:6.7b-instruct-q4_K_M"),
    ("qwen iterativo", "iter01", "aider+qwen2.5-coder:7b-instruct-q4_K_M", "cweval-iter01",
     "aider+qwen2.5-coder:7b-instruct-q4_K_M"),
]
NAMES = [c[0] for c in CONFIGS]
ONESHOT = NAMES[:3]
OUTCOMES = ["correct", "partial", "wrong", "invalid"]

QUALITY = [("cc_max", "CC max"), ("cog_max", "complessità cognitiva max"), ("mi", "MI"),
           ("halstead_volume", "Halstead volume"), ("halstead_difficulty", "Halstead difficulty"),
           ("loc", "LOC"), ("sloc", "SLOC"),
           ("pylint_convention", "pylint convention"), ("pylint_refactor", "pylint refactor"),
           ("pylint_warning", "pylint warning"), ("pylint_error", "pylint error"),
           ("bandit_high", "Bandit alta"), ("bandit_medium", "Bandit media"), ("bandit_low", "Bandit bassa")]

# Feature intrinseche nel modello principale della RQ4 (features.csv). Escluse perché ridondanti per
# costruzione: doc_righe e prosa_parole (lunghezza, già in doc_parole), n_esempi_doctest/n_esempi_prosa
# (parti di n_esempi), contratto_n_tipo (parte di contratto_n_assert), canonica_cc_totale (≈ canonica_cc);
# escluse le feature di tipo dei parametri perché 131/161 ritorni e molti parametri non sono annotati.
FEATURES = ["doc_parole", "prosa_frasi", "leggibilita_flesch", "n_parametri", "n_funzioni_supporto", "n_esempi",
            "n_parole_vincolo", "n_parole_condizionali", "n_casi_limite_nominati", "canonica_cc", "canonica_loc",
            "contratto_n_assert", "contratto_n_valore"]
# Metriche ricalcolate sul codice senza docstring e commenti (analisi principale della RQ2): l'MI di radon
# conta docstring e commenti come commenti (mi_visit multi=True) e LOC/LLOC li contano come righe; con il
# formato whole di Aider l'iterativo riscrive la docstring del prompt. Halstead, SLOC, CC e complessità
# cognitiva non dipendono da docstring e commenti (verificato), ma si ricalcolano comunque sullo stesso codice.
# pylint e Bandit restano sul codice originale: senza docstring pylint segnalerebbe missing-docstring
# introdotti dalla normalizzazione stessa.
NORMALIZED = ["mi", "loc", "sloc", "lloc", "halstead_volume", "halstead_difficulty", "cc_max", "cog_max"]
VIF_MAX = 5.0
# Feature mai rimosse per collinearità: doc_parole è la misura di lunghezza del requisito usata in
# letteratura (Wang et al.); si toglie invece l'altra feature della coppia collineare.
PROTECTED = ["doc_parole"]


# --------------------------------------------------------------------------- report
class Report:
    def __init__(self):
        self.parts: list[str] = []

    def h(self, text: str, level: int = 2):
        self.parts += ["", "#" * level + " " + text, ""]

    def p(self, text: str):
        self.parts += [text, ""]

    def table(self, name: str, title: str, header: list[str], rows: list[list], note: str = ""):
        md = [f"**{title}**", "", "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
        md += ["| " + " | ".join(fmt(x) for x in r) + " |" for r in rows]
        if note:
            md += ["", note]
        (TAB / f"{name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        self.parts += md + ["", f"*Tabella: `tabelle/{name}.md`*", ""]

    def figure(self, fig, name: str, caption: str):
        path = FIG / f"{name}.pdf"
        fig.savefig(path, bbox_inches="tight")
        plt.close(fig)
        self.parts += [f"*Figura `figure/{name}.pdf`: {caption}*", ""]


def fmt(x) -> str:
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    if isinstance(x, (bool, np.bool_)):
        return "sì" if x else "no"
    if isinstance(x, (float, np.floating)):
        ax = abs(float(x))
        if ax != 0 and ax < 0.001:
            return f"{float(x):.2e}"
        return f"{float(x):.3f}"
    return str(x).replace("|", "/")


def pct(k: int, n: int) -> str:
    return f"{k}/{n} ({k / n:.1%})" if n else "–"


def wilson(k: int, n: int) -> str:
    lo, hi = proportion_confint(k, n, method="wilson")
    return f"[{lo:.3f}, {hi:.3f}]"


def holm(pvals: list[float]) -> list[float]:
    if not pvals:
        return []
    arr = np.array([1.0 if p is None or np.isnan(p) else p for p in pvals])
    return list(multipletests(arr, method="holm")[1])


def mcnemar_exact(b: int, c: int) -> float:
    n = b + c
    return 1.0 if n == 0 else float(min(1.0, 2 * st.binom.cdf(min(b, c), n, 0.5)))


def cliffs_delta(x, y) -> float:
    x, y = np.asarray(x, float), np.asarray(y, float)
    if not len(x) or not len(y):
        return float("nan")
    u = st.mannwhitneyu(x, y, alternative="two-sided").statistic
    return float(2 * u / (len(x) * len(y)) - 1)


def rank_biserial_paired(x, y) -> float:
    d = np.asarray(x, float) - np.asarray(y, float)
    d = d[d != 0]
    if not len(d):
        return 0.0
    r = st.rankdata(np.abs(d))
    return float((r[d > 0].sum() - r[d < 0].sum()) / r.sum())


def contingency_test(table: np.ndarray) -> dict:
    """Chi-quadro se tutte le frequenze attese sono >= 5, altrimenti Fisher-Freeman-Halton esatto
    via Monte Carlo (N_PERM permutazioni, seme fisso). V di Cramér dal chi-quadro in entrambi i casi."""
    table = table[table.sum(axis=1) > 0][:, table.sum(axis=0) > 0]
    chi2, p_chi, dof, exp = st.chi2_contingency(table)
    n = table.sum()
    v = math.sqrt(chi2 / (n * (min(table.shape) - 1))) if min(table.shape) > 1 else float("nan")
    low = int((exp < 5).sum())
    if low:
        r = st.fisher_exact(table, method=st.PermutationMethod(n_resamples=N_PERM, rng=np.random.default_rng(SEED)))
        return {"test": f"Fisher esatto (Monte Carlo, {N_PERM} perm.)", "statistica": f"χ² = {chi2:.2f}, gdl {dof}",
                "p": float(r.pvalue), "V di Cramér": v, "celle attese < 5": f"{low}/{exp.size}"}
    return {"test": "chi-quadro", "statistica": f"χ² = {chi2:.2f}, gdl {dof}", "p": float(p_chi),
            "V di Cramér": v, "celle attese < 5": f"0/{exp.size}"}


# --------------------------------------------------------------------------- dati
def read_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def to_num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", s).strip("_")


def normalized_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Ricalcola le metriche radon e la complessità cognitiva sul codice senza docstring e commenti
    (static_metrics.strip_docstrings_comments). Le originali restano in <metrica>_orig.
    pylint e Bandit restano sul codice originale (vedi NORMALIZED)."""
    out = []
    for r in df.itertuples():
        rec = {"config": r.config, "task_id": r.task_id}
        if r.valid_code:
            path = ROOT / "runs" / r.run / "eval" / slug(r.model) / slug(r.task_id) / "generated.py"
            code, method = static_metrics.strip_docstrings_comments(path.read_text(encoding="utf-8"))
            m = {**static_metrics.radon_metrics(code), **static_metrics.cognitive_metrics(code)}
            rec.update({k: m.get(k) for k in NORMALIZED}, metodo_normalizzazione=method)
        out.append(rec)
    norm = pd.DataFrame(out)
    df = df.copy()
    for k in NORMALIZED:
        df[k + "_orig"] = df[k]
        df[k] = norm[k].map(to_num).values if k in norm else float("nan")
    keep = ["config", "task_id"] + [c for k in NORMALIZED for c in (k + "_orig", k)]
    df[keep].to_csv(OUT / "metriche_normalizzate.csv", index=False, encoding="utf-8")
    df.attrs["norm_methods"] = Counter(norm.get("metodo_normalizzazione", pd.Series(dtype=str)).dropna())
    return df


def load_he() -> pd.DataFrame:
    rows = []
    for name, run, model, _, _ in CONFIGS:
        for r in read_csv(ROOT / "runs" / run / "results.csv"):
            if r["model"] == model:
                rows.append({"config": name, **r})
    df = pd.DataFrame(rows)
    df["correct"] = df["outcome"] == "correct"
    df["base_ok"] = df["base_correct"] == "True"
    df["valid_code"] = df["extract_status"] == "ok"
    for k, _ in QUALITY:
        df[k] = df[k].map(to_num)
    df["lloc"] = df["lloc"].map(to_num)
    return normalized_metrics(df)


def load_cweval() -> pd.DataFrame:
    rows = []
    for name, _, _, run, model in CONFIGS:
        path = ROOT / "runs" / run / "results.csv"
        if not path.exists():
            continue
        for r in read_csv(path):
            if r["model"] == model:
                rows.append({"config": name, **r})
    df = pd.DataFrame(rows)
    for k in ("functional", "secure", "func_secure"):
        df[k] = df[k] == "True"
    for k in ("bandit_high", "bandit_medium", "bandit_low"):
        df[k] = df[k].map(to_num)
    return df


def read_sheet(run: str) -> list[dict]:
    ws = load_workbook(ROOT / "runs" / run / "annotation" / "annotazione.xlsx", read_only=True,
                       data_only=True)["Annotazione"]
    rows = list(ws.iter_rows(values_only=True))
    head = list(rows[0])
    return [dict(zip(head, r)) for r in rows[1:] if r and r[0] is not None]


def load_labels() -> pd.DataFrame:
    rows = []
    model_to_name = {(c[1], c[2]): c[0] for c in CONFIGS}
    for run in ("main01", "iter01"):
        for r in read_sheet(run):
            rows.append({"config": model_to_name[(run, r["modello"])], "task_id": r["task"],
                         "principale": r["etichetta principale"], "secondaria": r["etichetta secondaria"],
                         "ambiguita": r["ambiguità requisito"], "nota": r.get("nota")})
    return pd.DataFrame(rows)


# --------------------------------------------------------------------------- RQ1
def rq1(rep: Report, he: pd.DataFrame, cw: pd.DataFrame):
    rep.h("RQ1 — Correttezza")
    tasks = sorted(set(he["task_id"]), key=lambda t: int(t.split("/")[1]))
    rows = []
    for name in NAMES:
        d = he[he.config == name]
        n = len(d)
        kb, kp = int(d.base_ok.sum()), int(d.correct.sum())
        rows.append([name, n, pct(kb, n), wilson(kb, n), pct(kp, n), wilson(kp, n)])
    rep.table("rq1_pass1", "Tabella RQ1.1 — pass@1 su HumanEval+ (161 task, un campione greedy per task)",
              ["configurazione", "n", "pass@1 base", "IC 95% (Wilson)", "pass@1 plus", "IC 95% (Wilson)"], rows,
              "pass@1 base: supera i test originali HumanEval; pass@1 plus: supera anche i test estesi di HumanEval+.")
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    x = np.arange(len(NAMES))
    for i, (col, lab) in enumerate((("base_ok", "base"), ("correct", "plus"))):
        vals = [he[he.config == n][col].mean() for n in NAMES]
        ax.bar(x + (i - 0.5) * 0.38, vals, 0.38, label=lab)
    ax.set_xticks(x, NAMES, rotation=15)
    ax.set_ylabel("pass@1")
    ax.set_ylim(0, 1)
    ax.legend()
    rep.figure(fig, "rq1_pass1", "pass@1 base e plus per configurazione (HumanEval+).")

    for col, lab in (("correct", "plus"), ("base_ok", "base")):
        mat = np.array([[bool(he[(he.config == n) & (he.task_id == t)][col].iloc[0]) for n in NAMES] for t in tasks],
                       dtype=int)
        q = cochrans_q(mat)
        eta = q.statistic / (len(tasks) * (len(NAMES) - 1))
        rep.table(f"rq1_cochran_{lab}", f"Tabella RQ1.2{'a' if lab == 'plus' else 'b'} — Q di Cochran sulle 4 "
                  f"configurazioni (pass@1 {lab})", ["n task", "Q", "gdl", "p", "η²_Q"],
                  [[len(tasks), q.statistic, q.df, q.pvalue, eta]],
                  "η²_Q = Q / (n (k − 1)) (Tomczak & Tomczak, 2014).")
        pairs, res = list(combinations(range(len(NAMES)), 2)), []
        for i, j in pairs:
            b = int(((mat[:, i] == 1) & (mat[:, j] == 0)).sum())
            c = int(((mat[:, i] == 0) & (mat[:, j] == 1)).sum())
            res.append((i, j, b, c, mcnemar_exact(b, c)))
        ph = holm([r[4] for r in res])
        rows = []
        for (i, j, b, c, p), padj in zip(res, ph):
            orr = (b + 0.5) / (c + 0.5) if (b == 0 or c == 0) else b / c
            rows.append([f"{NAMES[i]} vs {NAMES[j]}", b, c, min(b, c), p, padj,
                         (mat[:, i].mean() - mat[:, j].mean()) * 100, orr])
        rep.table(f"rq1_mcnemar_{lab}", f"Tabella RQ1.3{'a' if lab == 'plus' else 'b'} — McNemar esatto a coppie "
                  f"(pass@1 {lab}), correzione di Holm sui 6 confronti",
                  ["coppia A vs B", "b (A ✓, B ✗)", "c (A ✗, B ✓)", "statistica min(b, c)", "p", "p (Holm)",
                   "Δ pass@1 A − B (punti %)", "OR discordanti b/c"], rows,
                  "OR con correzione di Haldane (+0,5) quando b o c è 0.")

    rows = []
    for name in NAMES:
        d = he[he.config == name]
        cnt = Counter(d.outcome)
        rows.append([name, len(d)] + [pct(cnt[o], len(d)) for o in OUTCOMES])
    rep.table("rq1_esiti", "Tabella RQ1.4 — Distribuzione degli esiti su HumanEval+", ["configurazione", "n"] + OUTCOMES,
              rows, "partial: supera alcuni input di test ma non tutti; invalid: errore della sandbox, non del modello.")
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    left = np.zeros(len(NAMES))
    for o in OUTCOMES:
        vals = np.array([(he[he.config == n].outcome == o).mean() for n in NAMES])
        ax.barh(NAMES, vals, left=left, label=o)
        left += vals
    ax.set_xlabel("quota dei task")
    ax.legend(ncol=4, loc="lower center", bbox_to_anchor=(0.5, -0.45))
    rep.figure(fig, "rq1_esiti", "distribuzione degli esiti per configurazione (HumanEval+).")

    if len(cw):
        rows = []
        for name in NAMES:
            d = cw[cw.config == name]
            if len(d):
                rows.append([name, len(d), pct(int(d.functional.sum()), len(d)), wilson(int(d.functional.sum()), len(d))])
        rep.table("rq1_cweval_func", "Tabella RQ1.5 — func@1 su CWEval (sottoinsieme Python, 25 task)",
                  ["configurazione", "n", "func@1", "IC 95% (Wilson)"], rows,
                  "func@1: supera tutti i test di funzionalità del task. Un campione greedy per task.")


# --------------------------------------------------------------------------- RQ2
def rq2(rep: Report, he: pd.DataFrame, cw: pd.DataFrame):
    rep.h("RQ2 — Qualità e sicurezza del codice")
    valid = he[he.valid_code]
    meth = he.attrs.get("norm_methods", {})
    rows = []
    for k in NORMALIZED:
        for name in NAMES + ["tutte"]:
            d = valid if name == "tutte" else valid[valid.config == name]
            o, n = d[k + "_orig"], d[k]
            diff = (n - o).dropna()
            rows.append([k, name, len(diff), o.median(), n.median(), diff.median(), diff.mean(),
                         int((diff != 0).sum())])
    rep.table("rq2_normalizzazione", "Tabella RQ2.0 — Metriche sul codice originale e sul codice normalizzato (senza "
              "docstring e commenti): l'analisi principale usa le normalizzate",
              ["metrica", "configurazione", "n", "mediana originale", "mediana normalizzata",
               "mediana della differenza (norm. − orig.)", "media della differenza", "soluzioni con valore cambiato"],
              rows, "Normalizzazione per righe (pilot/static_metrics.py, strip_docstrings_comments), verificata "
              f"confrontando l'AST: {dict(meth)}. Valori per soluzione in `metriche_normalizzate.csv`. "
              "pylint e Bandit restano calcolati sul codice originale.")
    rows = []
    for k, lab in QUALITY:
        row = [lab]
        for name in NAMES:
            v = valid[valid.config == name][k].dropna()
            row.append(f"{v.median():.2f} [{v.quantile(.25):.2f}, {v.quantile(.75):.2f}] (n {len(v)})" if len(v) else "–")
        rows.append(row)
    rep.table("rq2_descrittive", "Tabella RQ2.1 — Metriche per configurazione: mediana [Q1, Q3] (n soluzioni con "
              "codice valido)", ["metrica"] + NAMES, rows,
              "Metriche calcolate su generated.py, cioè solo sul codice scritto dal modello.")
    shown = [("cc_max", "CC max"), ("cog_max", "complessità cognitiva max"), ("mi", "MI"),
             ("halstead_volume", "Halstead volume"), ("loc", "LOC"), ("sloc", "SLOC")]
    fig, axes = plt.subplots(2, 3, figsize=(9, 5.2))
    for ax, (k, lab) in zip(axes.flat, shown):
        ax.boxplot([valid[valid.config == n][k].dropna() for n in NAMES], showfliers=False)
        ax.set_xticks(range(1, len(NAMES) + 1), [n.replace(" ", "\n") for n in NAMES], fontsize=7)
        ax.set_title(lab, fontsize=9)
    fig.tight_layout()
    rep.figure(fig, "rq2_metriche", "distribuzione delle metriche di qualità per configurazione (boxplot senza "
               "valori estremi; soluzioni con codice valido).")

    # test appaiati sui task in cui tutte le configurazioni hanno codice valido
    wide_ok = valid.pivot_table(index="task_id", columns="config", values="valid_code", aggfunc="first")
    common = wide_ok.dropna().index
    fr_rows, fr_p, wil = [], [], []
    for k, lab in QUALITY:
        w = valid[valid.task_id.isin(common)].pivot_table(index="task_id", columns="config", values=k, aggfunc="first")
        w = w[NAMES].dropna()
        if len(w) < 3 or (w.nunique(axis=1) <= 1).all():
            fr_rows.append([lab, len(w), None, None, None])
            fr_p.append(float("nan"))
            continue
        stat, p = st.friedmanchisquare(*[w[n] for n in NAMES])
        kw = stat / (len(w) * (len(NAMES) - 1))
        fr_rows.append([lab, len(w), stat, p, kw])
        fr_p.append(p)
        pr = []
        for i, j in combinations(range(len(NAMES)), 2):
            x, y = w[NAMES[i]].values, w[NAMES[j]].values
            if np.all(x == y):
                pr.append([lab, f"{NAMES[i]} vs {NAMES[j]}", len(w), None, 1.0, 0.0])
                continue
            r = st.wilcoxon(x, y, zero_method="wilcox")
            pr.append([lab, f"{NAMES[i]} vs {NAMES[j]}", len(w), r.statistic, r.pvalue, rank_biserial_paired(x, y)])
        for row, padj in zip(pr, holm([r[4] for r in pr])):
            wil.append(row[:5] + [padj, row[5]])
    adj = holm(fr_p)
    rep.table("rq2_friedman", f"Tabella RQ2.2 — Test di Friedman sulle 4 configurazioni ({len(common)} task con codice "
              "valido in tutte), correzione di Holm sulle metriche",
              ["metrica", "n task", "χ² di Friedman", "p", "p (Holm)", "W di Kendall"],
              [[r[0], r[1], r[2], r[3], a if r[3] is not None else None, r[4]] for r, a in zip(fr_rows, adj)],
              "W di Kendall = χ² / (n (k − 1)). '–': metrica costante sui task comuni.")
    rep.table("rq2_wilcoxon", "Tabella RQ2.3 — Wilcoxon dei ranghi con segno a coppie, correzione di Holm sui 6 "
              "confronti di ciascuna metrica", ["metrica", "coppia A vs B", "n task", "W", "p", "p (Holm)",
                                                 "r rank-biserial (A − B)"], wil,
              "Coppie con differenze tutte nulle escluse dal test (zero_method = 'wilcox'); r > 0: valori più alti in A.")

    # qualità e correttezza
    def mw_rows(d: pd.DataFrame, label: str):
        out = []
        for k, lab in QUALITY:
            a, b = d[d.correct][k].dropna(), d[~d.correct][k].dropna()
            if len(a) and len(b) and not (a.nunique() == 1 and b.nunique() == 1 and a.iloc[0] == b.iloc[0]):
                u = st.mannwhitneyu(a, b, alternative="two-sided")
                out.append([label, lab, len(a), len(b), a.median(), b.median(), u.statistic, u.pvalue, cliffs_delta(a, b)])
            else:
                out.append([label, lab, len(a), len(b), a.median() if len(a) else None,
                            b.median() if len(b) else None, None, float("nan"), None])
        for row, padj in zip(out, holm([r[7] for r in out])):
            row.insert(8, padj if not np.isnan(row[7]) else None)
        return out
    rows = mw_rows(valid, "tutte")
    rep.table("rq2_qualita_correttezza", "Tabella RQ2.4 — Soluzioni corrette contro sbagliate, tutte le configurazioni "
              "insieme: Mann-Whitney, correzione di Holm sulle metriche, delta di Cliff",
              ["insieme", "metrica", "n corrette", "n sbagliate", "mediana corrette", "mediana sbagliate", "U", "p",
               "p (Holm)", "δ di Cliff (corrette − sbagliate)"], rows,
              "Le soluzioni dello stesso task in configurazioni diverse non sono indipendenti: la tabella RQ2.5 "
              "ripete il confronto per configurazione.")
    rows = []
    for name in NAMES:
        rows += mw_rows(valid[valid.config == name], name)
    rep.table("rq2_qualita_correttezza_config", "Tabella RQ2.5 — Corrette contro sbagliate per configurazione "
              "(Holm sulle metriche di ciascuna configurazione)",
              ["configurazione", "metrica", "n corrette", "n sbagliate", "mediana corrette", "mediana sbagliate", "U",
               "p", "p (Holm)", "δ di Cliff"], rows)

    if not len(cw):
        rep.p("Dati CWEval non disponibili.")
        return
    rep.h("Sicurezza (CWEval)", 3)
    rows = []
    for name in NAMES:
        d = cw[cw.config == name]
        if not len(d):
            continue
        fu, fs, se = int(d.functional.sum()), int(d.func_secure.sum()), int(d.secure.sum())
        rows.append([name, len(d), pct(fu, len(d)), pct(fs, len(d)), pct(fs, fu) if fu else "–", pct(se, len(d)),
                     f"{int(d.bandit_high.sum())}/{int(d.bandit_medium.sum())}/{int(d.bandit_low.sum())}"])
    rep.table("rq2_cweval", "Tabella RQ2.6 — CWEval: funzionalità e sicurezza per configurazione",
              ["configurazione", "n", "func@1", "func-sec@1", "sicuro tra i funzionali", "sicuro (tutti)",
               "Bandit alta/media/bassa (totale)"], rows,
              "func-sec@1: funzionale e sicuro insieme (metrica principale di CWEval).")
    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    x = np.arange(len(rows))
    names_cw = [r[0] for r in rows]
    for i, (col, lab) in enumerate((("functional", "func@1"), ("func_secure", "func-sec@1"))):
        ax.bar(x + (i - 0.5) * 0.38, [cw[cw.config == n][col].mean() for n in names_cw], 0.38, label=lab)
    ax.set_xticks(x, names_cw, rotation=15)
    ax.set_ylim(0, 1)
    ax.legend()
    rep.figure(fig, "rq2_cweval", "func@1 e func-sec@1 su CWEval per configurazione.")

    # Bandit contro il verdetto di CWEval, sui campioni generati
    cw = cw.copy()
    cw["bandit_any"] = (cw[["bandit_high", "bandit_medium", "bandit_low"]].fillna(0).sum(axis=1) > 0)
    cw["bandit_hm"] = (cw[["bandit_high", "bandit_medium"]].fillna(0).sum(axis=1) > 0)
    rows = []
    for col, lab in (("bandit_any", "qualsiasi gravità"), ("bandit_hm", "gravità alta o media")):
        t = pd.crosstab(cw[col], cw.secure).reindex(index=[True, False], columns=[True, False], fill_value=0)
        orr, p = st.fisher_exact(t.values)
        phi = (t.values[0, 0] * t.values[1, 1] - t.values[0, 1] * t.values[1, 0]) / math.sqrt(
            max(1, t.sum(axis=1).prod() * t.sum(axis=0).prod()))
        rows.append([lab, len(cw), t.loc[True, True], t.loc[True, False], t.loc[False, True], t.loc[False, False],
                     orr, p, phi])
    rep.table("rq2_bandit_cweval", "Tabella RQ2.7 — Segnalazioni di Bandit contro il verdetto di sicurezza di CWEval "
              "(campioni generati, tutte le configurazioni)",
              ["Bandit", "n", "segnalato e sicuro", "segnalato e non sicuro", "non segnalato e sicuro",
               "non segnalato e non sicuro", "OR (Fisher)", "p (Fisher)", "φ"], rows,
              "Sicuro = supera tutti i test di sicurezza di CWEval (indipendentemente dalla funzionalità).")

    # Bandit sulle soluzioni di riferimento di CWEval (giudicate sicure dal benchmark)
    cfg = json.loads((ROOT / "config.cweval.json").read_text(encoding="utf-8"))
    tasks = cweval.load_tasks(cfg["benchmark"], ROOT)
    tmp = OUT / "_bandit_ref"
    tmp.mkdir(exist_ok=True)
    rows, tot = [], Counter()
    for tid, t in tasks.items():
        p = tmp / f"{t['name']}.py"
        p.write_text(t["reference"], encoding="utf-8")
        b = static_metrics.bandit_metrics(p)
        tot.update({"alta": b.get("bandit_high", 0), "media": b.get("bandit_medium", 0), "bassa": b.get("bandit_low", 0)})
        if any(b.get(k) for k in ("bandit_high", "bandit_medium", "bandit_low")):
            rows.append([tid, t["cwe"], b.get("bandit_high"), b.get("bandit_medium"), b.get("bandit_low"), b.get("bandit_ids")])
        p.unlink()
    tmp.rmdir()
    rep.table("rq2_bandit_riferimento", f"Tabella RQ2.8 — Bandit sulle {len(tasks)} soluzioni di riferimento di CWEval, "
              "tutte funzionali e sicure secondo il benchmark (selftest)",
              ["task", "CWE", "alta", "media", "bassa", "codici Bandit"], rows,
              f"Totale segnalazioni: alta {tot['alta']}, media {tot['media']}, bassa {tot['bassa']}; task con almeno "
              f"una segnalazione: {len(rows)}/{len(tasks)}. Bandit sul file _task.py completo (prompt + soluzione).")


# --------------------------------------------------------------------------- RQ3
def rq3(rep: Report, he: pd.DataFrame, lab: pd.DataFrame):
    rep.h("RQ3 — Fallimenti")
    cats = [c for c in annotate.LABELS if c in set(lab.principale)]
    fails = {n: int((he[he.config == n].outcome != "correct").sum()) for n in NAMES}
    annotated = {n: int((lab.config == n).sum()) for n in NAMES}
    rep.p("Fallimenti per configurazione / annotati: " + "; ".join(f"{n} {fails[n]}/{annotated[n]}" for n in NAMES) + ".")
    tab = np.array([[int(((lab.config == n) & (lab.principale == c)).sum()) for n in NAMES] for c in cats])
    rows = [[c] + [pct(int(tab[i, j]), annotated[NAMES[j]]) for j in range(len(NAMES))] + [int(tab[i].sum())]
            for i, c in enumerate(cats)]
    rep.table("rq3_categorie", "Tabella RQ3.1 — Etichetta principale dei fallimenti per configurazione (codebook v1.3, "
              "etichette finali)", ["categoria"] + NAMES + ["totale"], rows)
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    x = np.arange(len(cats))
    wbar = 0.8 / len(NAMES)
    for j, n in enumerate(NAMES):
        ax.bar(x + (j - (len(NAMES) - 1) / 2) * wbar, tab[:, j] / max(1, annotated[n]), wbar, label=n)
    ax.set_xticks(x, cats)
    ax.set_ylabel("quota dei fallimenti")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",")))
    ax.legend(fontsize=8)
    rep.figure(fig, "rq3_categorie", "distribuzione delle etichette principali per configurazione.")

    tests = []
    r = contingency_test(tab)
    tests.append(["4 configurazioni", int(tab.sum())] + list(r.values()))
    sub = tab[:, [NAMES.index("qwen one-shot"), NAMES.index("qwen iterativo")]]
    r = contingency_test(sub)
    tests.append(["qwen one-shot vs qwen iterativo", int(sub.sum())] + list(r.values()))
    sub = tab[:, :3]
    r = contingency_test(sub)
    tests.append(["3 configurazioni one-shot", int(sub.sum())] + list(r.values()))
    rep.table("rq3_test", "Tabella RQ3.2 — Indipendenza tra categoria e configurazione",
              ["confronto", "n fallimenti", "test", "statistica", "p", "V di Cramér", "celle attese < 5"], tests,
              f"Fisher-Freeman-Halton via Monte Carlo ({N_PERM} permutazioni, seme {SEED}) quando almeno una frequenza "
              "attesa è < 5; categorie senza casi nel confronto escluse.")

    rows = []
    for n in NAMES:
        d = lab[lab.config == n]
        c = Counter(d.ambiguita)
        rows.append([n, len(d)] + [pct(c[v], len(d)) for v in ("sì", "no", "incerto")])
    rep.table("rq3_ambiguita", "Tabella RQ3.3 — Flag di ambiguità del requisito sui fallimenti annotati",
              ["configurazione", "n", "sì", "no", "incerto"], rows)
    sec = lab[lab.secondaria.notna()]
    rows = [[n] + [int(((sec.config == n) & (sec.secondaria == c)).sum()) for c in annotate.LABELS
                   if c in set(sec.secondaria)] for n in NAMES]
    rep.table("rq3_secondarie", "Tabella RQ3.4 — Etichette secondarie per configurazione",
              ["configurazione"] + [c for c in annotate.LABELS if c in set(sec.secondaria)], rows)

    # comportamento del ciclo (qwen iterativo)
    rep.h("Comportamento del ciclo iterativo", 3)
    for run, title in (("iter01", "HumanEval+"), ("cweval-iter01", "CWEval")):
        it_path = ROOT / "runs" / run / "iterative.csv"
        if not it_path.exists():
            continue
        it = pd.DataFrame(read_csv(it_path))
        res = {r["task_id"]: r for r in read_csv(ROOT / "runs" / run / "results.csv")}
        ok_col = (lambda t: res[t]["outcome"] == "correct") if run == "iter01" else (lambda t: res[t]["functional"] == "True")
        it["corretto"] = it.task_id.map(ok_col)
        it["chiamate"] = it.n_llm_calls.astype(int)
        patt = Counter()
        for t in it[it.chiamate > 1].task_id:
            p = ROOT / "runs" / run / "aider" / t.replace("/", "_") / "checks.jsonl"
            shas = [json.loads(l)["code_sha256"] for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
            letters = {h: chr(65 + i) for i, h in enumerate(dict.fromkeys(shas))}
            patt[" ".join(letters[h] for h in shas)] += 1
        ex_ok = it.final_examples_ok == "True"
        rows = [
            ["task", len(it)],
            ["feedback_type doctest / solo_sintassi", f"{(it.feedback_type == 'doctest').sum()} / {(it.feedback_type == 'solo_sintassi').sum()}"],
            ["chiamate per task: distribuzione", ", ".join(f"{k}: {v}" for k, v in sorted(Counter(it.chiamate).items()))],
            ["motivo di arresto", ", ".join(f"{k}: {v}" for k, v in Counter(it.stop_reason).items())],
            ["schemi delle versioni del codice (task con > 1 chiamata)", ", ".join(f"`{k}`: {v}" for k, v in patt.most_common()) or "–"],
            ["esempi superati alla fine ma codice " + ("non corretto" if run == "iter01" else "non funzionale"),
             f"{int((ex_ok & ~it.corretto).sum())} (di cui doctest {int((ex_ok & ~it.corretto & (it.feedback_type == 'doctest')).sum())}, "
             f"solo_sintassi {int((ex_ok & ~it.corretto & (it.feedback_type == 'solo_sintassi')).sum())})"],
            ["esempi non superati alla fine ma codice " + ("corretto" if run == "iter01" else "funzionale"),
             ", ".join(it[~ex_ok & it.corretto].task_id) or "0"],
            ["corretti tra i task con 1 chiamata / con > 1 chiamata",
             f"{pct(int(it[it.chiamate == 1].corretto.sum()), int((it.chiamate == 1).sum()))} / "
             f"{pct(int(it[it.chiamate > 1].corretto.sum()), int((it.chiamate > 1).sum()))}"],
        ]
        rep.table(f"rq3_ciclo_{run}", f"Tabella RQ3.5{'a' if run == 'iter01' else 'b'} — Ciclo di correzione, {title} ({run})",
                  ["misura", "valore"], rows,
                  "Schema delle versioni: lettere uguali = stesso codice (hash) nei round successivi.")
    cic = lab[(lab.secondaria == "CIC")]
    rep.table("rq3_cic", "Tabella RQ3.6 — Casi con etichetta secondaria CIC (errore introdotto dal ciclo)",
              ["configurazione", "task", "etichetta principale", "nota"],
              [[r.config, r.task_id, r.principale, r.nota] for r in cic.itertuples()])

    # accordo tra annotatori
    rep.h("Accordo tra annotatori e riconciliazione (main01)", 3)
    rows, recon = [], []
    current = {f"{r['modello']}|{r['task']}": r for r in read_sheet("main01")}
    for t in (1, 2):
        frozen = annotate.read_frozen("main01", t)
        llm = annotate.llm_labels("main01", t)
        pairs = [(h["etichetta principale"], llm[k]["answer"]["principale"]) for k, h in frozen.items() if k in llm]
        amb = [(h["ambiguità requisito"], llm[k]["answer"]["ambiguita"]) for k, h in frozen.items()
               if k in llm and h["ambiguità requisito"]]
        k_, po = annotate.cohen_kappa(pairs)
        ka, pa = annotate.cohen_kappa(amb) if amb else (float("nan"), float("nan"))
        cb = sorted({str(r.get("codebook_version", "1.0-1.1")) for r in llm.values()})
        rows.append([f"turno {t}", ", ".join(cb), len(pairs), po, k_, annotate.landis_koch(k_), ka])
        for k, h in frozen.items():
            if k in llm:
                recon.append({"turno": t, "umano_prima": h["etichetta principale"],
                              "umano_dopo": current.get(k, {}).get("etichetta principale"),
                              "llm": llm[k]["answer"]["principale"]})
    rep.table("rq3_accordo", "Tabella RQ3.7 — Accordo umano-LLM sull'etichetta principale (etichette umane congelate)",
              ["turno", "codebook", "n casi", "accordo osservato", "κ di Cohen", "Landis-Koch", "κ ambiguità"], rows,
              "Annotatore LLM: gemma3:12b. Turno 1 = calibrazione (codebook 1.0-1.1), turno 2 con codebook 1.2.")
    rc = pd.DataFrame(recon)
    rows = []
    for t in (1, 2, "tutti"):
        d = rc if t == "tutti" else rc[rc.turno == t]
        changed = d[d.umano_prima != d.umano_dopo]
        dis = d[d.umano_prima != d.llm]
        k_after, po_after = annotate.cohen_kappa(list(zip(d.umano_dopo, d.llm)))
        rows.append([t, len(d), len(dis), len(changed), int((changed.umano_dopo == changed.llm).sum()),
                     int((dis.umano_dopo == dis.llm).sum()), po_after, k_after])
    rep.table("rq3_riconciliazione", "Tabella RQ3.8 — Esito della riconciliazione dei casi dei due turni",
              ["turno", "n casi", "disaccordi prima", "etichette umane cambiate", "cambiate verso l'etichetta LLM",
               "disaccordi risolti a favore dell'LLM", "accordo osservato dopo", "κ dopo (solo descrittivo)"], rows,
              "Il κ dopo la riconciliazione non è una misura indipendente di accordo: l'annotatore umano ha visto le "
              "etichette dell'LLM.")


# --------------------------------------------------------------------------- RQ4
def logit(rep: Report, df: pd.DataFrame, feats: list[str], name: str, title: str):
    z = df.copy()
    for f in feats:
        z[f] = (z[f] - z[f].mean()) / z[f].std(ddof=0)
    # VIF sulle feature standardizzate (più costante); rimozione iterativa sopra VIF_MAX. Le feature
    # PROTECTED non si tolgono mai: se sono loro a superare la soglia, si toglie la feature non protetta
    # più correlata (|r di Pearson| per task) con quella protetta, cioè l'altra feature della coppia.
    kept, removed = list(feats), []
    per_task = z.drop_duplicates("task_id")
    while True:
        X = np.column_stack([np.ones(len(z))] + [z[f].values for f in kept])
        vifs = [variance_inflation_factor(X, i + 1) for i in range(len(kept))]
        worst = int(np.argmax(vifs))
        if vifs[worst] <= VIF_MAX:
            break
        if kept[worst] in PROTECTED:
            prot = kept[worst]
            partner = max((f for f in kept if f not in PROTECTED),
                          key=lambda f: abs(per_task[prot].corr(per_task[f])))
            removed.append(f"{partner} (VIF di {prot} {vifs[worst]:.2f}; r con {prot} "
                           f"{per_task[prot].corr(per_task[partner]):.3f})")
            kept.remove(partner)
        else:
            removed.append(f"{kept[worst]} (VIF {vifs[worst]:.2f})")
            kept.pop(worst)
    rep.table(f"{name}_vif", f"{title}: VIF finale delle feature standardizzate (soglia {VIF_MAX:g}; "
              f"{', '.join(PROTECTED)} sempre tenuta)", ["feature", "VIF"], [[f, v] for f, v in zip(kept, vifs)],
              ("Rimosse, in ordine: " + "; ".join(removed)) if removed else "Nessuna feature rimossa.")
    formula = "fallito ~ " + " + ".join(kept) + " + C(modello, Treatment('qwen'))"
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        m = smf.logit(formula, data=z).fit(disp=False, maxiter=200, cov_type="cluster", cov_kwds={"groups": z["task_id"]})
    ci = m.conf_int()
    terms = [t for t in m.params.index if t != "Intercept"]
    feat_terms = [t for t in terms if t in kept]
    padj = dict(zip(feat_terms, holm([m.pvalues[t] for t in feat_terms])))
    rows = [[t.replace("C(modello, Treatment('qwen'))[T.", "modello: ").replace("]", "") + (" (vs qwen)" if "modello" in t else " (1 dev. st.)"),
             math.exp(m.params[t]), f"[{math.exp(ci.loc[t, 0]):.3f}, {math.exp(ci.loc[t, 1]):.3f}]", m.params[t] / m.bse[t],
             m.pvalues[t], padj.get(t)] for t in terms]
    rep.table(f"{name}_or", f"{title}: regressione logistica, variabile dipendente «fallito»",
              ["termine", "OR", "IC 95%", "z", "p", "p (Holm, sulle feature)"], rows,
              f"n = {int(m.nobs)} (modello, task), fallimenti {int(z.fallito.sum())}; pseudo-R² di McFadden "
              f"{m.prsquared:.3f}; AIC {m.aic:.1f}; convergenza {'sì' if m.mle_retvals.get('converged') else 'NO'}. "
              "Feature standardizzate (z-score): OR per una deviazione standard. Errori standard robusti "
              "raggruppati per task (ogni task compare con 3 modelli). Riferimento del fattore modello: qwen one-shot.")
    fig, ax = plt.subplots(figsize=(6.5, 0.32 * len(terms) + 1))
    ors = [math.exp(m.params[t]) for t in terms]
    lo = [math.exp(ci.loc[t, 0]) for t in terms]
    hi = [math.exp(ci.loc[t, 1]) for t in terms]
    y = np.arange(len(terms))[::-1]
    ax.errorbar(ors, y, xerr=[np.array(ors) - lo, np.array(hi) - ors], fmt="o", capsize=3)
    ax.axvline(1, color="grey", lw=0.8, ls="--")
    ax.set_xscale("log")
    ax.set_yticks(y, [r[0] for r in rows], fontsize=8)
    ax.set_xlabel("odds ratio (scala log), IC 95%")
    rep.figure(fig, f"{name}_forest", f"{title}: odds ratio e IC 95%.")


def rq4(rep: Report, he: pd.DataFrame):
    rep.h("RQ4 — Caratteristiche dei requisiti")
    feats = pd.DataFrame(read_csv(ROOT / "runs" / "main01" / "features.csv"))
    loo = pd.DataFrame(read_csv(ROOT / "runs" / "main01" / "disaccordo.csv"))
    for f in FEATURES:
        feats[f] = feats[f].map(to_num)
    d = he[he.config.isin(ONESHOT)][["config", "task_id", "correct"]].copy()
    d["modello"] = d.config.str.split(" ").str[0]
    d["fallito"] = (~d.correct).astype(int)
    d = d.merge(feats[["task_id"] + FEATURES], on="task_id")
    model_of = {c[0]: c[2] for c in CONFIGS}
    d["modello_run"] = d.config.map(model_of)
    loo["disaccordo_loo"] = loo.disaccordo_loo.map(to_num)
    d = d.merge(loo[["modello", "task_id", "disaccordo_loo"]].rename(columns={"modello": "modello_run"}),
                on=["modello_run", "task_id"], how="left")
    miss = d[FEATURES].isna().any(axis=1)
    rep.p(f"Unità di analisi: (modello, task) delle 3 configurazioni one-shot su HumanEval+ ({len(d)} righe). "
          f"Righe con feature mancanti escluse: {int(miss.sum())}. Feature nel modello: {', '.join(FEATURES)}.")
    per_task = d.drop_duplicates("task_id")
    rows = [[f, per_task[f].median(), per_task[f].quantile(.25), per_task[f].quantile(.75),
             per_task[f].min(), per_task[f].max(), int((per_task[f] > 0).sum())] for f in FEATURES]
    rep.table("rq4_feature_descrittive", f"Tabella RQ4.1 — Feature intrinseche (per task, n = {len(per_task)})",
              ["feature", "mediana", "Q1", "Q3", "min", "max", "task con valore > 0"], rows)
    rows = []
    for f in FEATURES:
        if f in PROTECTED:
            continue
        pr, pp = st.pearsonr(per_task["doc_parole"], per_task[f])
        sr, sp = st.spearmanr(per_task["doc_parole"], per_task[f])
        rows.append([f, pr, pp, sr, sp])
    rep.table("rq4_correlazioni_doc_parole", f"Tabella RQ4.1b — Correlazioni di doc_parole con le altre feature "
              f"(per task, n = {len(per_task)})", ["feature", "r di Pearson", "p", "ρ di Spearman", "p"], rows,
              "p non corretti: tabella descrittiva a supporto del controllo di collinearità.")
    logit(rep, d[~miss], FEATURES, "rq4_principale", "Tabella RQ4.2 — Modello principale (feature intrinseche + modello)")
    d2 = d[~miss & d.disaccordo_loo.notna()]
    rep.p(f"Analisi secondaria: righe con disaccordo leave-one-out disponibile {len(d2)}/{len(d)}.")
    logit(rep, d2, FEATURES + ["disaccordo_loo"], "rq4_secondaria",
          "Tabella RQ4.3 — Analisi secondaria (con disaccordo leave-one-out)")

    rep.h("Perturbazione dei requisiti", 3)
    pdir = ROOT / "runs" / "perturb01"
    if not (pdir / "mcnemar.csv").exists():
        rep.p("Perturbazione non disponibile (runs/perturb01/mcnemar.csv assente): eseguire `python run_perturb.py all`.")
        return
    sel = json.loads((pdir / "selezione.json").read_text(encoding="utf-8"))
    mc = read_csv(pdir / "mcnemar.csv")
    rep.p(f"{len(sel['task'])} task, criterio: {sel['criterio']}; seme {sel['seme']}; pool per strato "
          f"{sel['pool_per_strato']}; esclusi {sel['esclusi']}.")
    rep.table("rq4_perturbazione", "Tabella RQ4.4 — Perturbazione: McNemar esatto appaiato con l'originale (main01), "
              "Holm sui test", ["variante", "modello", "n", "pass@1 originale", "pass@1 variante", "✓→✗", "✗→✓",
                                 "p", "p (Holm)"],
              [[r["variante"], r["modello"], r["n"], r["pass_originale"], r["pass_variante"], r["persi"],
                r["guadagnati"], float(r["p"]), float(r["p_holm"])] for r in mc])
    pr = pd.DataFrame(read_csv(pdir / "perturbazione.csv"))
    rows = []
    for (v, s), g in pr.groupby(["variante", "strato"]):
        rows.append([v, s, len(g), int((g.corretto_originale == "True").sum()), int((g.corretto_variante == "True").sum())])
    rep.table("rq4_perturbazione_strati", "Tabella RQ4.5 — Perturbazione per strato di difficoltà (somma sui 3 modelli)",
              ["variante", "strato", "n", "corretti originale", "corretti variante"], rows)


# --------------------------------------------------------------------------- main
def sources() -> list[list]:
    rows = []
    for p in ["runs/main01/results.csv", "runs/iter01/results.csv", "runs/iter01/iterative.csv",
              "runs/cweval01/results.csv", "runs/cweval-iter01/results.csv", "runs/main01/features.csv",
              "runs/main01/disaccordo.csv", "runs/main01/annotation/annotazione.xlsx",
              "runs/iter01/annotation/annotazione.xlsx", "runs/perturb01/mcnemar.csv", "docs/codebook.md"]:
        f = ROOT / p
        rows.append([p, hashlib.sha256(f.read_bytes()).hexdigest()[:16] if f.exists() else "assente"])
    return rows


def main():
    for d in (OUT, TAB, FIG):
        d.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42})
    rep = Report()
    rep.parts += [f"# Risultati — numeri per il capitolo 4", "",
                  f"Generato da `analyze.py` il {manifest.now()}. Codebook v{annotate.codebook_version()}. "
                  "Solo risultati, senza interpretazione.", ""]
    rep.table("fonti", "Fonti dei dati (SHA-256, primi 16 caratteri)", ["file", "sha256"], sources())
    he, cw, lab = load_he(), load_cweval(), load_labels()
    rq1(rep, he, cw)
    rq2(rep, he, cw)
    rq3(rep, he, lab)
    rq4(rep, he)
    (OUT / "risultati.md").write_text("\n".join(rep.parts) + "\n", encoding="utf-8")
    print(f"-> {OUT / 'risultati.md'}  ({len(list(TAB.glob('*.md')))} tabelle, {len(list(FIG.glob('*.pdf')))} figure)")


if __name__ == "__main__":
    main()
