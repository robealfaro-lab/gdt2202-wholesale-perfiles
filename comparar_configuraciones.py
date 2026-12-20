"""Comparación de configuraciones de clustering (feed forward S2): efecto de la redundancia
lácteos–abarrotes–detergentes. K-means k = 3 con la misma semilla en tres espacios de variables."""
import sys
import numpy as np, pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, adjusted_rand_score
from itertools import combinations
df = pd.read_csv(sys.argv[1]); seg = pd.read_csv(sys.argv[2])
CAT = ['frescos','lacteos','abarrotes','congelados','detergentes_papel','delicatessen']
Z = df[[f'z_{c}' for c in CAT]].to_numpy()
pca = PCA(random_state=42).fit(Z)
n90 = int(np.searchsorted(np.cumsum(pca.explained_variance_ratio_), 0.80) + 1)
P = pca.transform(Z)[:, :n90]
# composición: log-ratio centrado (clr) de las participaciones, estandarizado
pct = df[[f'pct_{c}' for c in CAT]].to_numpy()
clr = np.log(pct) - np.log(pct).mean(axis=1, keepdims=True)
C = StandardScaler().fit_transform(clr)
base = seg['segmento_id'].to_numpy()
filas = []
for nombre, X in [('Base: z (log1p + estandarización)', Z), (f'PCA sobre z ({n90} CP, ≥80 % var.)', P), ('Composición (clr de % de gasto)', C)]:
    km = KMeans(3, n_init=50, random_state=42).fit(X)
    ejec = [KMeans(3, n_init=10, random_state=s).fit(X).labels_ for s in range(10)]
    filas.append({'configuracion': nombre,
                  'silueta': round(silhouette_score(X, km.labels_), 3),
                  'ari_10_ejecuciones': round(float(np.mean([adjusted_rand_score(a, b) for a, b in combinations(ejec, 2)])), 3),
                  'tamano_minimo': int(np.bincount(km.labels_).min()),
                  'ari_vs_base': round(adjusted_rand_score(base, km.labels_), 3),
                  'ari_vs_canal': round(adjusted_rand_score(df['canal'], km.labels_), 3)})
t = pd.DataFrame(filas); print(t.to_string(index=False))
print('varianza acumulada PCA:', np.round(np.cumsum(pca.explained_variance_ratio_), 3))
t.to_csv(sys.argv[3], index=False)
