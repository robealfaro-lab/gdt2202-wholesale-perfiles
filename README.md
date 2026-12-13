# Perfiles de clientes mayoristas — Preparación de datos y EDA

Proyecto de datos de la asignatura **GDT2202 Diseño y Gestión de Proyectos de Datos** (Duoc UC Online).
**Caso 2: Logística y distribución.** Autor: Roberto Alfaro Codoceo.

## Problema y objetivos (definidos en la Sumativa 1)
Un distribuidor mayorista de alimentos planifica stock y promociones solo con el canal (Horeca/Retail) y la región del
cliente. El proyecto busca identificar entre 3 y 5 **perfiles de clientes según la composición de su gasto anual** en
seis categorías, para diferenciar esa planificación. Metodología: CRISP-DM con iteraciones cortas.

| Objetivo específico | Estado |
|---|---|
| OE1 Calidad y preparación de datos | ✅ Completado en esta versión (Sumativa 2) |
| OE2 Segmentación (K-means y Ward) | ✅ 3 segmentos (13/12/2026, `notebooks/02_segmentacion.ipynb`); ver observación en `CHANGELOG.md` |
| OE3 Caracterización y contraste con canal/región | ✅ Perfiles en `docs/tablas/seg_perfiles.csv` (ARI con canal 0,346; con región −0,007) |
| OE4 Lineamientos y KPI | ⏳ Semana 8 |

## Estructura del repositorio
```
├── data/
│   ├── raw/wholesale_customers_data.csv      # original, nunca se modifica
│   └── processed/wholesale_preparado.csv     # salida validada del notebook
├── notebooks/01_preparacion_eda.ipynb        # carga, diagnóstico, limpieza, validación, EDA y gráficos
├── figures/                                  # figuras exportadas (PNG, 200 dpi)
├── docs/
│   ├── diccionario_datos.xlsx / .md          # 33 variables: tipo, rol, origen y transformación
│   ├── linaje_datos.md                       # fuente, licencia, huellas MD5 y flujo de datos
│   └── tablas/                               # evidencia en CSV (diagnóstico, validación, hallazgos)
├── docs_gen.py                               # genera el diccionario y el linaje desde el archivo preparado
├── requirements.txt
├── CHANGELOG.md                              # bitácora de cambios por etapa
└── README.md
```

## Cómo reproducir
1. Clonar el repositorio (o subir la carpeta a Google Colab / Drive).
2. Instalar dependencias: `pip install -r requirements.txt`
3. Abrir `notebooks/01_preparacion_eda.ipynb` y ejecutar **Reiniciar y ejecutar todo**.
4. Regenerar la documentación: `python docs_gen.py .`

El notebook detiene la ejecución si alguna de las 10 reglas de consistencia falla (sección 4) e imprime las huellas MD5
del archivo original y del preparado, que deben coincidir con `docs/linaje_datos.md`.

## Decisiones principales
- **Sin imputación ni eliminación de duplicados:** el diagnóstico encontró 0 nulos y 0 duplicados.
- **Atípicos conservados:** 108 clientes (24,5 %) tienen al menos un monto atípico (regla 1,5 × IQR). Son clientes reales
  de alto volumen; se marcan con `es_atipico` y se reduce su influencia con `log1p` en lugar de eliminarlos.
- **Formato:** columnas en español y snake_case, `id_cliente`, canal y región decodificados según la ficha UCI.
- **Variables para el modelamiento:** `z_*` (log1p + estandarización); alternativas de sensibilidad: `pct_*` y exclusión de atípicos.
- **Control de versiones:** Git con un commit por etapa. No se usa DVC porque los archivos de datos pesan menos de 200 KB
  y se versionan directamente en Git; las huellas MD5 cumplen la función de identificar la versión de los datos.

## Fuente de datos
Cardoso, M. (2013). *Wholesale customers* [Conjunto de datos]. UCI Machine Learning Repository.
https://doi.org/10.24432/C5030X · Licencia CC BY 4.0.
