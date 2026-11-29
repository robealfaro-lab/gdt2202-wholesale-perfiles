# Diccionario de datos — `data/processed/wholesale_preparado.csv`

Registros: 440 · Variables: 33 (8 originales renombradas o decodificadas + derivadas). Fuente: Cardoso (2013), UCI Machine Learning Repository, licencia CC BY 4.0. Archivo generado por `docs_gen.py`.

| Variable | Nombre original | Tipo | Rol | Descripción | Valores o rango | Origen | Transformación |
|---|---|---|---|---|---|---|---|
| id_cliente | — | Texto (string) | Identificador | Identificador correlativo según el orden de la fila en el archivo original. | C001 a C440 | Derivada | Creada en la sección 3.2 |
| canal_codigo | Channel | Entero (int64) | Trazabilidad | Código original del canal del cliente. | 1, 2 | Original | Solo renombrada |
| canal | Channel | Categórica nominal | Contraste | Canal del cliente según la ficha UCI (Cardoso, 2013). | Horeca (hoteles, restaurantes y cafés) = 298; Retail = 142 | Derivada | Decodificación 1 = Horeca, 2 = Retail |
| region_codigo | Region | Entero (int64) | Trazabilidad | Código original de la región del cliente. | 1, 2, 3 | Original | Solo renombrada |
| region | Region | Categórica nominal | Contraste | Región del cliente según la ficha UCI (Cardoso, 2013). | Lisboa = 77; Oporto = 47; Otra región = 316 | Derivada | Decodificación 1 = Lisboa, 2 = Oporto, 3 = Otra región |
| frescos | Fresh | Entero (int64) | Segmentación (fuente) | Gasto anual del cliente en frescos, en unidades monetarias (u.m.) no especificadas por la fuente. | 3 a 112.151 | Original | Solo renombrada; sin cambios en los valores |
| lacteos | Milk | Entero (int64) | Segmentación (fuente) | Gasto anual del cliente en lácteos, en unidades monetarias (u.m.) no especificadas por la fuente. | 55 a 73.498 | Original | Solo renombrada; sin cambios en los valores |
| abarrotes | Grocery | Entero (int64) | Segmentación (fuente) | Gasto anual del cliente en abarrotes, en unidades monetarias (u.m.) no especificadas por la fuente. | 3 a 92.780 | Original | Solo renombrada; sin cambios en los valores |
| congelados | Frozen | Entero (int64) | Segmentación (fuente) | Gasto anual del cliente en congelados, en unidades monetarias (u.m.) no especificadas por la fuente. | 25 a 60.869 | Original | Solo renombrada; sin cambios en los valores |
| detergentes_papel | Detergents_Paper | Entero (int64) | Segmentación (fuente) | Gasto anual del cliente en detergentes y papel, en unidades monetarias (u.m.) no especificadas por la fuente. | 3 a 40.827 | Original | Solo renombrada; sin cambios en los valores |
| delicatessen | Delicassen | Entero (int64) | Segmentación (fuente) | Gasto anual del cliente en delicatessen, en unidades monetarias (u.m.) no especificadas por la fuente. | 3 a 47.943 | Original | Solo renombrada; sin cambios en los valores |
| n_categorias_atipicas | — | Entero | Calidad | Número de categorías en que el cliente supera el límite 1,5 × IQR. | 0 a 6 | Derivada | Regla de Tukey sobre los datos originales |
| es_atipico | — | Booleano | Calidad / sensibilidad | Verdadero si el cliente tiene al menos una categoría atípica. | True = 108 | Derivada | n_categorias_atipicas ≥ 1 |
| tiene_monto_muy_bajo | — | Booleano | Calidad | Verdadero si el cliente tiene algún gasto anual menor a 10 u.m. | True = 13 | Derivada | Algún monto < 10 |
| gasto_total | — | Entero | Perfilamiento | Suma del gasto anual en las 6 categorías. | 904 a 199.891 | Derivada | Suma de las 6 categorías |
| pct_frescos | — | Decimal (0 a 1) | Perfilamiento (mix) | Participación de frescos en el gasto total del cliente. | 0 a 1 | Derivada | frescos / gasto_total |
| pct_lacteos | — | Decimal (0 a 1) | Perfilamiento (mix) | Participación de lácteos en el gasto total del cliente. | 0 a 1 | Derivada | lacteos / gasto_total |
| pct_abarrotes | — | Decimal (0 a 1) | Perfilamiento (mix) | Participación de abarrotes en el gasto total del cliente. | 0 a 1 | Derivada | abarrotes / gasto_total |
| pct_congelados | — | Decimal (0 a 1) | Perfilamiento (mix) | Participación de congelados en el gasto total del cliente. | 0 a 1 | Derivada | congelados / gasto_total |
| pct_detergentes_papel | — | Decimal (0 a 1) | Perfilamiento (mix) | Participación de detergentes y papel en el gasto total del cliente. | 0 a 1 | Derivada | detergentes_papel / gasto_total |
| pct_delicatessen | — | Decimal (0 a 1) | Perfilamiento (mix) | Participación de delicatessen en el gasto total del cliente. | 0 a 1 | Derivada | delicatessen / gasto_total |
| log_frescos | — | Decimal | Preparación | Gasto en frescos transformado con log(1 + x) para reducir la asimetría. | 1,39 a 11,63 | Derivada | numpy.log1p(frescos) |
| log_lacteos | — | Decimal | Preparación | Gasto en lácteos transformado con log(1 + x) para reducir la asimetría. | 4,03 a 11,21 | Derivada | numpy.log1p(lacteos) |
| log_abarrotes | — | Decimal | Preparación | Gasto en abarrotes transformado con log(1 + x) para reducir la asimetría. | 1,39 a 11,44 | Derivada | numpy.log1p(abarrotes) |
| log_congelados | — | Decimal | Preparación | Gasto en congelados transformado con log(1 + x) para reducir la asimetría. | 3,26 a 11,02 | Derivada | numpy.log1p(congelados) |
| log_detergentes_papel | — | Decimal | Preparación | Gasto en detergentes y papel transformado con log(1 + x) para reducir la asimetría. | 1,39 a 10,62 | Derivada | numpy.log1p(detergentes_papel) |
| log_delicatessen | — | Decimal | Preparación | Gasto en delicatessen transformado con log(1 + x) para reducir la asimetría. | 1,39 a 10,78 | Derivada | numpy.log1p(delicatessen) |
| z_frescos | — | Decimal | Segmentación (entrada al modelo) | Gasto log en frescos estandarizado (media 0, desviación 1). | -5,00 a 1,97 | Derivada | StandardScaler sobre log_frescos |
| z_lacteos | — | Decimal | Segmentación (entrada al modelo) | Gasto log en lácteos estandarizado (media 0, desviación 1). | -3,79 a 2,86 | Derivada | StandardScaler sobre log_lacteos |
| z_abarrotes | — | Decimal | Segmentación (entrada al modelo) | Gasto log en abarrotes estandarizado (media 0, desviación 1). | -6,36 a 2,70 | Derivada | StandardScaler sobre log_abarrotes |
| z_congelados | — | Decimal | Segmentación (entrada al modelo) | Gasto log en congelados estandarizado (media 0, desviación 1). | -3,16 a 2,90 | Derivada | StandardScaler sobre log_congelados |
| z_detergentes_papel | — | Decimal | Segmentación (entrada al modelo) | Gasto log en detergentes y papel estandarizado (media 0, desviación 1). | -3,17 a 2,24 | Derivada | StandardScaler sobre log_detergentes_papel |
| z_delicatessen | — | Decimal | Segmentación (entrada al modelo) | Gasto log en delicatessen estandarizado (media 0, desviación 1). | -4,09 a 3,18 | Derivada | StandardScaler sobre log_delicatessen |
