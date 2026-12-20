"""Figuras para la presentación EFT (formato lámina: fuentes grandes, sin título interno)."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import seaborn as sns

R = Path(sys.argv[1]); OUT = Path(sys.argv[2])
T = R / "docs" / "tablas"
plt.rcParams.update({"font.family": "Inter", "font.size": 15, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titlesize": 16})
NOM = {"frescos": "Frescos", "lacteos": "Lácteos", "abarrotes": "Abarrotes", "congelados": "Congelados",
       "detergentes_papel": "Detergentes\ny papel", "delicatessen": "Delicatessen"}
CANAL = {"Horeca": "#3A7DCE", "Retail": "#E07B39"}
coma = lambda v, d=2: f"{v:.{d}f}".replace(".", ",")

# F0 · Asimetría antes/después de log1p (evidencia de calidad, C4)
a = pd.read_csv(T / "asimetria_antes_despues.csv", index_col=0)
fig, ax = plt.subplots(figsize=(8, 5.2))
y = np.arange(len(a)); h = 0.38
ax.barh(y + h/2, a.asimetria_original, h, color="#B0B0B0", label="Original")
ax.barh(y - h/2, a.asimetria_log1p, h, color="#F2A900", label="Tras log(1 + x)")
for i, (o, l) in enumerate(zip(a.asimetria_original, a.asimetria_log1p)):
    ax.text(o + 0.15, i + h/2, coma(o), va="center", fontsize=13, color="#555")
    ax.text(min(l, 0) - 0.15, i - h/2, coma(l), va="center", ha="right", fontsize=13, color="#7A5600")
ax.set_yticks(y, [NOM[c].replace("\n", " ") for c in a.index]); ax.invert_yaxis()
ax.axvline(0, color="#333", lw=1); ax.set_xlim(-3, 13)
ax.set_xlabel("Coeficiente de asimetría (0 = simétrica)")
ax.legend(frameon=False, loc="upper right", bbox_to_anchor=(1, 0.75))
fig.tight_layout(); fig.savefig(OUT / "f0_asimetria.png", dpi=200); plt.close()

# F1 · Mapa de calor de correlaciones (H1)
c = pd.read_csv(R / "data" / "processed" / "wholesale_preparado.csv")[["frescos","lacteos","abarrotes","congelados","detergentes_papel","delicatessen"]].corr()
orden = ["lacteos", "abarrotes", "detergentes_papel", "frescos", "congelados", "delicatessen"]
c = c.loc[orden, orden]
lab = [NOM[k].replace("\n", " ") for k in orden]
fig, ax = plt.subplots(figsize=(7.4, 6.2))
mask = np.triu(np.ones_like(c, dtype=bool), 1)
sns.heatmap(c, mask=mask, annot=c.map(lambda v: coma(v)), fmt="", cmap="YlOrBr", vmin=0, vmax=1,
            linewidths=1.5, linecolor="white", cbar_kws={"shrink": .7, "label": "r de Pearson"},
            annot_kws={"fontsize": 14}, xticklabels=lab, yticklabels=lab, ax=ax)
ax.add_patch(plt.Rectangle((0, 0), 3, 3, fill=False, lw=3, ec="#222", clip_on=False))
ax.tick_params(axis="x", rotation=35); plt.setp(ax.get_xticklabels(), ha="right")
fig.tight_layout(); fig.savefig(OUT / "f1_correlacion.png", dpi=200); plt.close()

# F2 · Boxplot por canal (H2)
df = pd.read_csv(R / "data" / "processed" / "wholesale_preparado.csv")
largo = df.melt(id_vars=["canal"], value_vars=orden, var_name="cat", value_name="gasto")
largo["cat"] = pd.Categorical(largo["cat"].map(NOM), [NOM[k] for k in orden])
fig, ax = plt.subplots(figsize=(9, 5.4))
ax.axvspan(-0.5, 2.5, color="#FFF4CC", zorder=0)
sns.boxplot(data=largo, x="cat", y="gasto", hue="canal", hue_order=["Horeca", "Retail"], palette=CANAL,
            log_scale=True, width=0.7, gap=0.12, linewidth=1, fliersize=2, flierprops={"alpha": .4}, ax=ax, zorder=2)
med = df.groupby("canal")[orden].median()
for i, k in enumerate(orden):
    r = med.loc["Retail", k] / med.loc["Horeca", k]
    ax.text(i, 300000, "×" + coma(r, 1), ha="center", fontsize=15 if i < 3 else 12,
            fontweight="bold" if i < 3 else "normal", color="#222" if i < 3 else "#777")
ax.set_ylim(2, 1.2e6); ax.set_xlabel(""); ax.set_ylabel("Gasto anual (u.m., escala log.)")
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", ".")))
ax.tick_params(axis="x", labelsize=13)
ax.legend(title=None, frameon=False, loc="lower left", ncol=2)
fig.tight_layout(); fig.savefig(OUT / "f2_canal.png", dpi=200); plt.close()

# F3 · Selección de k (silueta y estabilidad)
m = pd.read_csv(T / "seg_metricas_k.csv")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.5, 4.6))
cols = ["#F2A900" if k == 3 else "#C8C8C8" for k in m.k]
a1.bar(m.k, m.silueta_kmeans, color=cols); a1.axhline(0.20, ls="--", color="#C0392B", lw=1.5)
for k, v in zip(m.k, m.silueta_kmeans): a1.text(k, v + 0.006, coma(v, 3), ha="center", fontsize=12)
a1.set_title("Silueta  (criterio ≥ 0,20 - - -)", loc="left"); a1.set_xlabel("Número de segmentos (k)"); a1.set_ylim(0, 0.34)
a2.bar(m.k, m.ari_10_ejecuciones, color=cols); a2.axhline(0.70, ls="--", color="#C0392B", lw=1.5)
for k, v in zip(m.k, m.ari_10_ejecuciones): a2.text(k, v + 0.015, coma(v, 2), ha="center", fontsize=12)
a2.set_title("ARI 10 ejecuciones  (criterio ≥ 0,70 - - -)", loc="left"); a2.set_xlabel("Número de segmentos (k)"); a2.set_ylim(0, 1.12)
for a_ in (a1, a2): a_.set_xticks(m.k); a_.set_yticks([])
a1.spines["left"].set_visible(False); a2.spines["left"].set_visible(False)
fig.tight_layout(); fig.savefig(OUT / "f3_seleccion_k.png", dpi=200); plt.close()

# F4 · Mix de compra por segmento
p = pd.read_csv(T / "seg_perfiles.csv").set_index("segmento")
p = p.loc[["Cocina de frescos", "Reposición de góndola", "Gran comprador mixto"]]
colc = {"frescos": "#2E7D32", "congelados": "#64B5F6", "lacteos": "#C9A227", "abarrotes": "#E3B505",
        "detergentes_papel": "#F2D16B", "delicatessen": "#9E9E9E"}
oc = ["frescos", "congelados", "lacteos", "abarrotes", "detergentes_papel", "delicatessen"]
fig, ax = plt.subplots(figsize=(11, 4.6))
etq = [f"{s}\n{p.loc[s,'clientes']} clientes · {coma(p.loc[s,'pct_gasto_cartera'],1)} % del gasto" for s in p.index]
izq = np.zeros(3)
for k in oc:
    v = p[k].to_numpy()
    ax.barh(etq, v, left=izq, color=colc[k], label=NOM[k].replace("\n", " "), edgecolor="white")
    for yy, (l, w) in enumerate(zip(izq, v)):
        if w >= 7: ax.text(l + w/2, yy, f"{w:.0f} %", ha="center", va="center", fontsize=13,
                           color="white" if k == "frescos" else "#222")
    izq += v
ax.set_xlim(0, 100); ax.invert_yaxis(); ax.set_xlabel("Participación media en el gasto del cliente (%)")
ax.legend(ncol=6, fontsize=12, frameon=False, loc="upper center", bbox_to_anchor=(0.4, -0.2), columnspacing=1, handlelength=1.2)
ax.tick_params(axis="y", labelsize=14)
fig.tight_layout(); fig.savefig(OUT / "f4_perfiles.png", dpi=200); plt.close()
print("ok")
