"""Analisi di sensibilità della RQ4: il modello principale di analyze.py rifatto senza n_funzioni_supporto
(diversa da zero in un solo task, HumanEval/10). Stessa procedura (z-score, doc_parole protetta, VIF > 5,
errori robusti per task, Holm sulle feature); stampa il confronto con il modello che la include.
Non scrive nulla: risultati.md resta invariato.

  python analysis/sens_rq4.py
"""
import math
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import analyze as A  # noqa: E402  (solo funzioni e costanti; main() non viene eseguito)

he = pd.DataFrame(A.read_csv(ROOT / "runs" / "main01" / "results.csv"))
feats = pd.DataFrame(A.read_csv(ROOT / "runs" / "main01" / "features.csv"))
for f in A.FEATURES:
    feats[f] = feats[f].map(A.to_num)
name_of = {c[2]: c[0].split(" ")[0] for c in A.CONFIGS[:3]}
d = he[he.model.isin(name_of)][["model", "task_id", "outcome"]].copy()
d["modello"] = d.model.map(name_of)
d["fallito"] = (d.outcome != "correct").astype(int)
d = d.merge(feats[["task_id"] + A.FEATURES], on="task_id")
print("righe", len(d), "fallimenti", d.fallito.sum(),
      "| task con n_funzioni_supporto > 0:", int((feats.n_funzioni_supporto > 0).sum()),
      feats.loc[feats.n_funzioni_supporto > 0, "task_id"].tolist())


def fit(features):
    z = d.copy()
    for f in features:
        z[f] = (z[f] - z[f].mean()) / z[f].std(ddof=0)
    kept, removed = list(features), []
    per_task = z.drop_duplicates("task_id")
    while True:
        X = np.column_stack([np.ones(len(z))] + [z[f].values for f in kept])
        vifs = [variance_inflation_factor(X, i + 1) for i in range(len(kept))]
        w = int(np.argmax(vifs))
        if vifs[w] <= A.VIF_MAX:
            break
        if kept[w] in A.PROTECTED:
            partner = max((f for f in kept if f not in A.PROTECTED),
                          key=lambda f: abs(per_task[kept[w]].corr(per_task[f])))
            removed.append(partner)
            kept.remove(partner)
        else:
            removed.append(kept[w])
            kept.pop(w)
    formula = "fallito ~ " + " + ".join(kept) + " + C(modello, Treatment('qwen'))"
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        m = smf.logit(formula, data=z).fit(disp=False, maxiter=200, cov_type="cluster",
                                           cov_kwds={"groups": z["task_id"]})
    ci = m.conf_int()
    padj = dict(zip(kept, A.holm([m.pvalues[f] for f in kept])))
    rows = {}
    for t in m.params.index:
        if t == "Intercept":
            continue
        rows[t] = dict(OR=math.exp(m.params[t]), lo=math.exp(ci.loc[t, 0]), hi=math.exp(ci.loc[t, 1]),
                       p=m.pvalues[t], p_holm=padj.get(t))
    return rows, removed, m, dict(zip(kept, vifs))


with_f, rem1, m1, v1 = fit(A.FEATURES)
without, rem2, m2, v2 = fit([f for f in A.FEATURES if f != "n_funzioni_supporto"])
print("rimosse per VIF: con", rem1, "| senza", rem2, "| VIF max senza", round(max(v2.values()), 2))
print(f"con: pseudo-R2 {m1.prsquared:.3f} AIC {m1.aic:.1f} | senza: pseudo-R2 {m2.prsquared:.3f} AIC {m2.aic:.1f}")
print(f"{'termine':<45}{'OR con':>8}{'p Holm con':>12}{'OR senza':>10}{'IC 95% senza':>18}{'p senza':>10}{'p Holm senza':>13}  sig. cambia?")
for t in with_f:
    a, b = with_f[t], without.get(t)
    lab = t.replace("C(modello, Treatment('qwen'))[T.", "modello: ").replace("]", "")
    pa = a["p_holm"] if a["p_holm"] is not None else a["p"]
    if b is None:
        print(f"{lab:<45}{a['OR']:>8.3f}{pa:>12.2e}{'(esclusa)':>10}")
        continue
    pb = b["p_holm"] if b["p_holm"] is not None else b["p"]
    ch = "SÌ" if (pa < 0.05) != (pb < 0.05) else "no"
    print(f"{lab:<45}{a['OR']:>8.3f}{pa:>12.2e}{b['OR']:>10.3f}   [{b['lo']:.3f}, {b['hi']:.3f}]{b['p']:>10.2e}"
          f"{(b['p_holm'] if b['p_holm'] is not None else float('nan')):>13.3f}  {ch}")
