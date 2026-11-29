# Bitácora de cambios

Registro de cada etapa del proyecto: qué cambió, en qué archivo y por qué. La versión más reciente va primero.

## 2026-11-28 · v1.0 · Documentación y entrega Sumativa 2
- Diccionario de datos (`docs/diccionario_datos.xlsx` y `.md`, 33 variables) y linaje con huellas MD5 (`docs/linaje_datos.md`).
- README final con estructura, pasos de reproducción y decisiones. Etiqueta `v1.0-sumativa2`.

## 2026-11-28 · v0.4 · EDA y visualizaciones
- Sección 5: hallazgo 1 (bloque abarrotes–detergentes/papel–lácteos, con sensibilidad sin atípicos), hallazgo 2
  (diferencias por canal con Mann-Whitney; región sin diferencias con Kruskal-Wallis) y hallazgo 3 (concentración del gasto).
- Sección 6: figura 1 (boxplot por canal) y figura 2 (mapa de calor de correlaciones) para el informe; figuras de apoyo 0, 3 y 4.

## 2026-11-28 · v0.3 · Limpieza, transformación y validación
- Sección 3: nombres en español/snake_case, `id_cliente`, decodificación de canal y región, marcas `es_atipico`,
  `n_categorias_atipicas` y `tiene_monto_muy_bajo`, `gasto_total`, participaciones `pct_*`, `log1p` y estandarización `z_*`.
- Evaluación de PCA (CP1 + CP2 = 71,3 % de la varianza): no se aplica reducción ahora; se reevalúa en el modelamiento.
- Sección 4: 10 reglas de consistencia con `assert` (todas cumplen) y exportación de `data/processed/wholesale_preparado.csv`.
- Decisión: los atípicos se conservan (clientes reales de alto volumen) en lugar de eliminarse.

## 2026-11-28 · v0.2 · Diagnóstico de calidad
- Sección 2: nulos (0), duplicados completos y en las 6 variables de gasto (0), formato (canal/región como int64,
  nombres mixtos, sin ID), rangos (sin negativos ni ceros; 15 montos < 10 u.m.) y atípicos IQR (108 clientes).
- Evidencia exportada en `docs/tablas/diagnostico_calidad.csv` y `atipicos_iqr.csv`.

## 2026-11-28 · v0.1 · Carga inicial
- Estructura de carpetas `data/raw`, `data/processed`, `notebooks`, `figures`, `docs`.
- Archivo original `Wholesale customers data.csv` (AVA, Forma B) copiado a `data/raw/` como `wholesale_customers_data.csv`.
- Notebook: configuración del entorno (versiones) y sección 1, carga y comprensión (440 × 8, tipos, descriptivos).
- **Ajuste de planificación:** la pauta de la Sumativa 2 delimita esta entrega a Data Understanding, Data Preparation y EDA.
  El OE2 (segmentación), previsto en la Sumativa 1 para la semana 6, se reprograma para la semana 7.

