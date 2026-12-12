# 🛒 Tienda SQL: Modelado relacional y consultas analíticas

Diseño de una base de datos relacional en **tercera forma normal (3FN)** para una tienda en línea, con carga de datos y 6 consultas SQL de nivel intermedio-avanzado (JOINs, CTEs, funciones de ventana, `HAVING`, `LEFT JOIN`).

> 📄 Documento teórico y metodológico: [`docs/teoria.md`](docs/teoria.md)

## Objetivo
Demostrar dominio de modelado de datos y SQL analítico aplicado a preguntas reales de negocio: ¿qué categorías generan más ingresos?, ¿quiénes son los mejores clientes?, ¿cómo crece la venta mes a mes?

## Requisitos
- Python 3.9 o superior (solo usa la biblioteca estándar: `sqlite3`, `csv`)
- SQLite 3.25+ (incluido con Python) para funciones de ventana
- Opcional: [DB Browser for SQLite](https://sqlitebrowser.org/) para explorar `tienda.db`

## Cómo ejecutarlo (paso a paso)
```bash
git clone https://github.com/DiegoCampos1003/tienda-sql-modelado.git
cd tienda-sql-modelado
python src/generar_datos.py   # 1. genera los CSV en ./data (semilla fija, reproducible)
python src/crear_db.py        # 2. crea tienda.db, carga datos y ejecuta las consultas
```
Los resultados se imprimen en consola. Las consultas están en [`sql/02_consultas.sql`](sql/02_consultas.sql).

## Estructura
```
tienda-sql-modelado/
├── README.md
├── docs/teoria.md          # porqué, para qué y cómo
├── sql/
│   ├── 01_esquema.sql      # DDL: tablas, llaves, restricciones e índices
│   └── 02_consultas.sql    # 6 consultas analíticas
├── src/
│   ├── generar_datos.py    # datos sintéticos reproducibles
│   └── crear_db.py         # carga + ejecución de consultas
└── data/                   # CSV (categorías, productos, clientes, pedidos, detalle)
```

## Modelo de datos
`categorias 1─N productos` · `clientes 1─N pedidos` · `pedidos 1─N detalle_pedido N─1 productos`

## Datos
Los datos son **sintéticos** (generados con `random.seed(42)`) para que el proyecto sea 100 % reproducible. Pesan menos de 1 MB.

## Habilidades demostradas
Modelado ER · Normalización · DDL con restricciones · JOINs · CTEs · Window functions (`RANK`, `LAG`) · Documentación técnica
