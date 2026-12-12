-- Esquema relacional (3FN) para una tienda en línea
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS detalle_pedido;
DROP TABLE IF EXISTS pedidos;
DROP TABLE IF EXISTS productos;
DROP TABLE IF EXISTS categorias;
DROP TABLE IF EXISTS clientes;

CREATE TABLE categorias (
    id_categoria INTEGER PRIMARY KEY,
    nombre       TEXT NOT NULL UNIQUE
);

CREATE TABLE productos (
    id_producto  INTEGER PRIMARY KEY,
    nombre       TEXT NOT NULL,
    id_categoria INTEGER NOT NULL REFERENCES categorias(id_categoria),
    precio       REAL NOT NULL CHECK (precio > 0),
    stock        INTEGER NOT NULL CHECK (stock >= 0)
);

CREATE TABLE clientes (
    id_cliente     INTEGER PRIMARY KEY,
    nombre         TEXT NOT NULL,
    email          TEXT NOT NULL UNIQUE,
    ciudad         TEXT NOT NULL,
    fecha_registro TEXT NOT NULL            -- formato ISO AAAA-MM-DD
);

CREATE TABLE pedidos (
    id_pedido  INTEGER PRIMARY KEY,
    id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
    fecha      TEXT NOT NULL,
    estado     TEXT NOT NULL CHECK (estado IN ('pagado','enviado','entregado','cancelado'))
);

CREATE TABLE detalle_pedido (
    id_pedido       INTEGER NOT NULL REFERENCES pedidos(id_pedido),
    id_producto     INTEGER NOT NULL REFERENCES productos(id_producto),
    cantidad        INTEGER NOT NULL CHECK (cantidad > 0),
    precio_unitario REAL    NOT NULL CHECK (precio_unitario > 0),
    PRIMARY KEY (id_pedido, id_producto)
);

CREATE INDEX idx_pedidos_cliente ON pedidos(id_cliente);
CREATE INDEX idx_pedidos_fecha   ON pedidos(fecha);
CREATE INDEX idx_productos_cat   ON productos(id_categoria);
