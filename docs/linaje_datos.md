# Linaje y metadatos de los datos

| Elemento | Detalle |
|---|---|
| Fuente | *Wholesale customers* (Cardoso, 2013). UCI Machine Learning Repository, https://doi.org/10.24432/C5030X. También en Kaggle y en el AVA de GDT2202 ("Forma B"). |
| Licencia | CC BY 4.0 (exige atribución de la fuente) |
| Periodo y unidad | Un solo periodo anual, sin fecha; montos en unidades monetarias (u.m.) no especificadas por la fuente |
| Archivo original | `data/raw/wholesale_customers_data.csv` · 440 × 8 · MD5 `a77e467b90b10ec157fef6de32feef05` · nunca se modifica |
| Proceso | `notebooks/01_preparacion_eda.ipynb`, secciones 2 a 4 (diagnóstico, limpieza, transformación y validación) |
| Archivo preparado | `data/processed/wholesale_preparado.csv` · 440 × 33 · MD5 `ad2c2dbe811e6bfd915501e9fb0569c2` |
| Validación | 10 reglas automáticas (`docs/tablas/validacion_consistencia.csv`), todas cumplidas |

## Flujo

```
data/raw/wholesale_customers_data.csv
  └─► notebook §2 diagnóstico ──► docs/tablas/diagnostico_calidad.csv, atipicos_iqr.csv
  └─► notebook §3 renombrar · id_cliente · decodificar canal/región · marcas de calidad · gasto_total · pct_ · log1p · z
  └─► notebook §4 validación (assert) ──► data/processed/wholesale_preparado.csv
  └─► notebook §5–6 EDA ──► figures/*.png, docs/tablas/hallazgo*.csv
```

Para comprobar que se usa la misma versión de los datos: `md5sum data/raw/*.csv data/processed/*.csv`
y comparar con las huellas de esta tabla (también se imprimen al ejecutar el notebook).
