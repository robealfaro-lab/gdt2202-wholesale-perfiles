"""Sumativa 3 - Ajuste menor de la Figura 4 de la Sumativa 2 (sin nuevos análisis).
Cambios: título-mensaje, orden de categorías (canasta de reposición juntas), énfasis visual
en la canasta y razones de medianas Retail/Horeca ya calculadas en la S2 (Tabla 4)."""
import sys
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import seaborn as sns

ruta_csv, salida = Path(sys.argv[1]), Path(sys.argv[2])
df = pd.read_csv(ruta_csv)

plt.rcParams.update({"font.family": "Inter", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False})
COLOR = {"Horeca": "#3A7DCE", "Retail": "#E07B39"}
orden = ["lacteos", "abarrotes", "detergentes_papel", "frescos", "congelados", "delicatessen"]
nombres = {"lacteos": "Lácteos", "abarrotes": "Abarrotes", "detergentes_papel": "Detergentes\ny papel",
           "frescos": "Frescos", "congelados": "Congelados", "delicatessen": "Delicatessen"}
largo = df.melt(id_vars=["id_cliente", "canal"], value_vars=orden, var_name="cat", value_name="gasto")
largo["cat"] = pd.Categorical(largo["cat"].map(nombres), [nombres[c] for c in orden])

fig, ax = plt.subplots(figsize=(10, 5.6))
ax.axvspan(-0.5, 2.5, color="#FFF4CC", zorder=0)
sns.boxplot(data=largo, x="cat", y="gasto", hue="canal", hue_order=["Horeca", "Retail"], palette=COLOR, log_scale=True, width=0.7,
            gap=0.12, linewidth=1, fliersize=2.2, flierprops={"alpha": 0.4}, ax=ax, zorder=2)
# Razón de medianas Retail / Horeca (Tabla 4 de la Sumativa 2)
med = df.groupby("canal")[orden].median()
for i, c in enumerate(orden):
    r = med.loc["Retail", c] / med.loc["Horeca", c]
    txt = f"×{r:.1f}".replace(".", ",")
    ax.text(i, 260000, txt, ha="center", va="bottom", fontsize=11 if i < 3 else 9,
            fontweight="bold" if i < 3 else "normal", color="#222" if i < 3 else "#777")
ax.text(1, 900000, "Canasta de reposición (correlación 0,66–0,92)", ha="center", fontsize=10,
        fontweight="bold", color="#7A5C00")
ax.text(4, 900000, "Razón de medianas Retail / Horeca", ha="center", fontsize=9, color="#777")
ax.set_ylim(2, 2.2e6)
ax.set_title("Retail compra entre 3,6 y 14,6 veces más que Horeca en la canasta de reposición,\n"
             "pero dentro de cada canal el gasto varía mucho: el canal no basta para planificar",
             fontsize=12.5, fontweight="bold", loc="left")
ax.set_xlabel("")
ax.set_ylabel("Gasto anual por cliente (u.m., escala log.)")
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", ".")))
ax.grid(True, axis="y", linewidth=0.5, alpha=0.6)
ax.legend(title=None, frameon=False, loc="lower left", ncol=2)
fig.text(0.01, 0.005, "Fuente: elaboración propia con Wholesale customers (Cardoso, 2013); n = 298 Horeca, "
         "142 Retail. Cajas: mediana y rango intercuartil.", fontsize=8, color="#555")
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(salida, dpi=200, bbox_inches="tight")
print(med.round(1).T.assign(razon=lambda t: (t.Retail / t.Horeca).round(2)))
