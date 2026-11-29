"""Genera el diccionario de datos (xlsx + md) y el registro de linaje a partir del conjunto preparado.
Uso: python docs_gen.py <raiz_repo>
"""
import hashlib
import sys
from pathlib import Path

import pandas as pd

R = Path(sys.argv[1])
df = pd.read_csv(R / 'data/processed/wholesale_preparado.csv')
raw = R / 'data/raw/wholesale_customers_data.csv'
proc = R / 'data/processed/wholesale_preparado.csv'

CAT = {'frescos': ('Fresh', 'frescos'), 'lacteos': ('Milk', 'lácteos'), 'abarrotes': ('Grocery', 'abarrotes'),
       'congelados': ('Frozen', 'congelados'), 'detergentes_papel': ('Detergents_Paper', 'detergentes y papel'),
       'delicatessen': ('Delicassen', 'delicatessen')}

filas = [
    ['id_cliente', '—', 'Texto (string)', 'Identificador', 'Identificador correlativo según el orden de la fila en el archivo original.', 'C001 a C440', 'Derivada', 'Creada en la sección 3.2'],
    ['canal_codigo', 'Channel', 'Entero (int64)', 'Trazabilidad', 'Código original del canal del cliente.', '1, 2', 'Original', 'Solo renombrada'],
    ['canal', 'Channel', 'Categórica nominal', 'Contraste', 'Canal del cliente según la ficha UCI (Cardoso, 2013).', 'Horeca (hoteles, restaurantes y cafés) = 298; Retail = 142', 'Derivada', 'Decodificación 1 = Horeca, 2 = Retail'],
    ['region_codigo', 'Region', 'Entero (int64)', 'Trazabilidad', 'Código original de la región del cliente.', '1, 2, 3', 'Original', 'Solo renombrada'],
    ['region', 'Region', 'Categórica nominal', 'Contraste', 'Región del cliente según la ficha UCI (Cardoso, 2013).', 'Lisboa = 77; Oporto = 47; Otra región = 316', 'Derivada', 'Decodificación 1 = Lisboa, 2 = Oporto, 3 = Otra región'],
]
for c, (orig, nom) in CAT.items():
    filas.append([c, orig, 'Entero (int64)', 'Segmentación (fuente)', f'Gasto anual del cliente en {nom}, en unidades monetarias (u.m.) no especificadas por la fuente.',
                  f'{df[c].min():,} a {df[c].max():,}'.replace(',', '.'), 'Original', 'Solo renombrada; sin cambios en los valores'])
filas += [
    ['n_categorias_atipicas', '—', 'Entero', 'Calidad', 'Número de categorías en que el cliente supera el límite 1,5 × IQR.', f"0 a {df['n_categorias_atipicas'].max()}", 'Derivada', 'Regla de Tukey sobre los datos originales'],
    ['es_atipico', '—', 'Booleano', 'Calidad / sensibilidad', 'Verdadero si el cliente tiene al menos una categoría atípica.', f"True = {int(df['es_atipico'].sum())}", 'Derivada', 'n_categorias_atipicas ≥ 1'],
    ['tiene_monto_muy_bajo', '—', 'Booleano', 'Calidad', 'Verdadero si el cliente tiene algún gasto anual menor a 10 u.m.', f"True = {int(df['tiene_monto_muy_bajo'].sum())}", 'Derivada', 'Algún monto < 10'],
    ['gasto_total', '—', 'Entero', 'Perfilamiento', 'Suma del gasto anual en las 6 categorías.', f"{df['gasto_total'].min():,} a {df['gasto_total'].max():,}".replace(',', '.'), 'Derivada', 'Suma de las 6 categorías'],
]
for c, (_, nom) in CAT.items():
    filas.append([f'pct_{c}', '—', 'Decimal (0 a 1)', 'Perfilamiento (mix)', f'Participación de {nom} en el gasto total del cliente.', '0 a 1', 'Derivada', f'{c} / gasto_total'])
for c, (_, nom) in CAT.items():
    filas.append([f'log_{c}', '—', 'Decimal', 'Preparación', f'Gasto en {nom} transformado con log(1 + x) para reducir la asimetría.', f"{df[f'log_{c}'].min():.2f} a {df[f'log_{c}'].max():.2f}".replace('.', ','), 'Derivada', f'numpy.log1p({c})'])
for c, (_, nom) in CAT.items():
    filas.append([f'z_{c}', '—', 'Decimal', 'Segmentación (entrada al modelo)', f'Gasto log en {nom} estandarizado (media 0, desviación 1).', f"{df[f'z_{c}'].min():.2f} a {df[f'z_{c}'].max():.2f}".replace('.', ','), 'Derivada', f'StandardScaler sobre log_{c}'])

dic = pd.DataFrame(filas, columns=['variable', 'nombre_original', 'tipo', 'rol', 'descripcion', 'valores_o_rango', 'origen', 'transformacion'])
assert list(dic['variable']) == list(df.columns), set(df.columns) ^ set(dic['variable'])

with pd.ExcelWriter(R / 'docs/diccionario_datos.xlsx', engine='openpyxl') as xw:
    dic.to_excel(xw, sheet_name='diccionario', index=False)
    ws = xw.sheets['diccionario']
    for col, w in zip('ABCDEFGH', [24, 18, 20, 26, 70, 40, 11, 40]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = 'A2'

md = ['# Diccionario de datos — `data/processed/wholesale_preparado.csv`', '',
      f'Registros: {len(df)} · Variables: {df.shape[1]} (8 originales renombradas o decodificadas + derivadas). '
      'Fuente: Cardoso (2013), UCI Machine Learning Repository, licencia CC BY 4.0. Archivo generado por `docs_gen.py`.', '',
      '| Variable | Nombre original | Tipo | Rol | Descripción | Valores o rango | Origen | Transformación |',
      '|---|---|---|---|---|---|---|---|']
md += ['| ' + ' | '.join(str(v) for v in r) + ' |' for r in filas]
(R / 'docs/diccionario_datos.md').write_text('\n'.join(md) + '\n', encoding='utf-8')


def h(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


lin = f"""# Linaje y metadatos de los datos

| Elemento | Detalle |
|---|---|
| Fuente | *Wholesale customers* (Cardoso, 2013). UCI Machine Learning Repository, https://doi.org/10.24432/C5030X. También en Kaggle y en el AVA de GDT2202 ("Forma B"). |
| Licencia | CC BY 4.0 (exige atribución de la fuente) |
| Periodo y unidad | Un solo periodo anual, sin fecha; montos en unidades monetarias (u.m.) no especificadas por la fuente |
| Archivo original | `data/raw/wholesale_customers_data.csv` · 440 × 8 · MD5 `{h(raw)}` · nunca se modifica |
| Proceso | `notebooks/01_preparacion_eda.ipynb`, secciones 2 a 4 (diagnóstico, limpieza, transformación y validación) |
| Archivo preparado | `data/processed/wholesale_preparado.csv` · {len(df)} × {df.shape[1]} · MD5 `{h(proc)}` |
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
"""
(R / 'docs/linaje_datos.md').write_text(lin, encoding='utf-8')
print('diccionario:', len(dic), 'variables')
