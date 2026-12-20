# Bitácora de cambios

Registro de cada etapa del proyecto: qué cambió, en qué archivo y por qué. La versión más reciente va primero.

## 2026-12-20 · v1.2 · Comparación de configuraciones y figuras EFT
- `comparar_configuraciones.py`: K-means k = 3 en tres espacios (base z, PCA 3 CP con 82 % de varianza, composición clr). Resultado en `docs/tablas/seg_configuraciones.csv`: PCA ARI 0,984 vs. base (silueta 0,331); composición ARI 0,328 (silueta 0,231). Se mantiene la base. Responde al feed forward de la Sumativa 2.
- `figuras_eft.py`: figuras de la presentación EFT a partir de los datos procesados.

## 2026-12-13 · v1.1 · Segmentación de clientes (OE2)
- Nuevo `notebooks/02_segmentacion.ipynb`: K-means y Ward sobre `z_*`, k = 2 a 6; inercia (codo), silueta, ARI entre 10
  ejecuciones (criterio de la Sumativa 1), ARI con una sola inicialización, ARI bootstrap y ARI K-means vs. Ward en
  `docs/tablas/seg_metricas_k.csv`.
- Selección k = 3 (único k del rango 3–5 que cumple los tres criterios): silueta 0,259; ARI 0,978 entre 10 ejecuciones
  (n_init = 10 cada una); tamaño mínimo 81. k = 4 y k = 5 no cumplen la silueta (0,189 y 0,192).
- **Observaciones de robustez:** ARI 0,643 con una sola inicialización y 0,444 entre K-means y Ward; ARI bootstrap 0,860.
  Sensibilidad con y sin los 108 atípicos: ARI 0,792. Contraste: ARI 0,346 con canal y −0,007 con región.
- Perfiles en `docs/tablas/seg_perfiles.csv`; figura `figures/figura05_segmentos_mix_canal.png`; asignación en
  `data/processed/wholesale_segmentado.csv`.
- **Nota de planificación:** el OE2 estaba previsto para la semana 6 (Sumativa 1) y se reprogramó a la semana 7, pero no
  se ejecutó entonces. Se realiza en esta fecha, después de la Sumativa 2.
- Script `figura_s3.py`: ajuste de diseño de la figura 1 de la Sumativa 2 para el informe de la Sumativa 3.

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

