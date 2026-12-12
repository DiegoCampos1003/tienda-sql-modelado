# Documento teórico y metodológico: Tienda SQL

## 1. ¿Por qué? (problemática y contexto)
Un negocio de comercio electrónico acumula ventas en hojas de cálculo dispersas. Esto produce **redundancia** (el mismo cliente o precio repetido en cientos de filas), **anomalías de actualización** (cambiar el precio de un producto obliga a editar muchas filas) y **dificultad analítica** (responder una pregunta simple requiere fórmulas frágiles). Un modelo relacional bien diseñado resuelve estos problemas y garantiza la integridad de la información.

## 2. ¿Para qué? (objetivo e impacto)
**Objetivo general:** diseñar e implementar una base de datos relacional normalizada y explotarla con SQL para generar información útil para la toma de decisiones.

**Objetivos específicos**
1. Modelar el dominio con un diagrama entidad-relación.
2. Normalizar hasta 3FN y definir restricciones de integridad.
3. Responder seis preguntas de negocio con consultas SQL.

**Impacto esperado:** una fuente única de verdad, consultas rápidas gracias a los índices y análisis reproducibles por cualquier analista.

## 3. ¿Cómo? (fundamento teórico y metodología)

### 3.1 Marco teórico
- **Modelo relacional (Codd, 1970):** los datos se organizan en relaciones (tablas) formadas por tuplas (filas) y atributos (columnas). Las operaciones se basan en el álgebra relacional (selección σ, proyección π, unión ⋈).
- **Modelo entidad-relación:** entidades (cliente, producto, pedido), atributos y cardinalidades (1:N, N:M). Las relaciones N:M se resuelven con una tabla intermedia, aquí `detalle_pedido` entre `pedidos` y `productos`.
- **Normalización:**
  - *1FN:* valores atómicos, sin grupos repetidos.
  - *2FN:* sin dependencias parciales de la llave compuesta. En `detalle_pedido`, `cantidad` y `precio_unitario` dependen de (`id_pedido`, `id_producto`) completo.
  - *3FN:* sin dependencias transitivas. La ciudad del cliente no se guarda en `pedidos`; el nombre de la categoría no se guarda en `productos`.
- **Integridad:** `PRIMARY KEY` (integridad de entidad), `FOREIGN KEY` (integridad referencial), `CHECK` y `NOT NULL` (integridad de dominio).
- **Índices B-tree:** aceleran búsquedas y `JOIN` sobre columnas frecuentes, con un costo menor en escrituras.
- **Funciones de ventana:** calculan sobre un conjunto de filas relacionadas sin colapsarlas (`RANK() OVER (PARTITION BY ...)`, `LAG()`).

### 3.2 Decisión de diseño: `precio_unitario` en `detalle_pedido`
El precio se **copia** al momento de la venta porque el precio del catálogo cambia con el tiempo y el histórico no debe alterarse. No es una violación de 3FN: es un dato histórico distinto del precio vigente.

### 3.3 Metodología paso a paso
1. **Requerimientos:** se listan las preguntas de negocio (sección 2).
2. **Diseño conceptual:** diagrama ER con cinco entidades.
3. **Diseño lógico:** tablas en 3FN con llaves y restricciones (`sql/01_esquema.sql`).
4. **Diseño físico:** índices sobre `id_cliente`, `fecha` e `id_categoria`.
5. **Datos:** generación sintética con semilla fija (`src/generar_datos.py`). Se hace que ~15 % de clientes no compren, para poder probar un `LEFT JOIN`.
6. **Carga:** `src/crear_db.py` ejecuta el DDL e inserta los CSV por lotes con `executemany`.
7. **Explotación:** seis consultas (`sql/02_consultas.sql`), cada una con una técnica distinta.
8. **Validación:** conteos por tabla tras la carga; el motor rechaza violaciones de llaves y restricciones.

### 3.4 Preguntas y técnicas
| # | Pregunta de negocio | Técnica |
|---|---|---|
| 1 | ¿Ingresos por categoría? | JOIN múltiple + GROUP BY |
| 2 | ¿Mejores 5 clientes? | CTE |
| 3 | ¿Productos líderes por categoría? | `RANK() OVER (PARTITION BY)` |
| 4 | ¿Crecimiento mensual? | `LAG()` |
| 5 | ¿Clientes que nunca compraron? | LEFT JOIN + IS NULL |
| 6 | ¿Ticket promedio por ciudad? | HAVING |

Los pedidos cancelados se excluyen de los ingresos por regla de negocio.

## 4. Limitaciones y trabajo futuro
Los datos son sintéticos, así que los patrones (por ejemplo, la estacionalidad) no reflejan un negocio real. Como mejora se podría migrar a PostgreSQL, agregar vistas y procedimientos almacenados, y analizar los planes de ejecución con `EXPLAIN QUERY PLAN`.

## 5. Referencias
- Codd, E. F. (1970). *A Relational Model of Data for Large Shared Data Banks.* CACM.
- Elmasri, R. y Navathe, S. *Fundamentals of Database Systems.* Pearson.
- Documentación de SQLite: Window Functions. https://www.sqlite.org/windowfunctions.html
