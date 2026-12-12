-- Consulta 1: Ingresos por categoría (JOIN + GROUP BY)
SELECT c.nombre AS categoria,
       COUNT(DISTINCT d.id_pedido) AS pedidos,
       SUM(d.cantidad * d.precio_unitario) AS ingresos
FROM detalle_pedido d
JOIN pedidos p    ON p.id_pedido = d.id_pedido AND p.estado <> 'cancelado'
JOIN productos pr ON pr.id_producto = d.id_producto
JOIN categorias c ON c.id_categoria = pr.id_categoria
GROUP BY c.nombre
ORDER BY ingresos DESC;

-- Consulta 2: Top 5 clientes por gasto total (CTE)
WITH gasto AS (
    SELECT p.id_cliente, SUM(d.cantidad * d.precio_unitario) AS total
    FROM pedidos p
    JOIN detalle_pedido d ON d.id_pedido = p.id_pedido
    WHERE p.estado <> 'cancelado'
    GROUP BY p.id_cliente
)
SELECT cl.nombre, cl.ciudad, ROUND(g.total, 2) AS gasto_total
FROM gasto g
JOIN clientes cl ON cl.id_cliente = g.id_cliente
ORDER BY g.total DESC
LIMIT 5;

-- Consulta 3: Ranking de productos dentro de su categoría (función de ventana)
WITH ventas AS (
    SELECT pr.nombre AS producto, c.nombre AS categoria,
           SUM(d.cantidad) AS unidades
    FROM detalle_pedido d
    JOIN productos pr ON pr.id_producto = d.id_producto
    JOIN categorias c ON c.id_categoria = pr.id_categoria
    GROUP BY pr.id_producto
)
SELECT categoria, producto, unidades,
       RANK() OVER (PARTITION BY categoria ORDER BY unidades DESC) AS posicion
FROM ventas
ORDER BY categoria, posicion
LIMIT 12;

-- Consulta 4: Ingresos mensuales y crecimiento vs mes anterior (LAG)
WITH mensual AS (
    SELECT strftime('%Y-%m', p.fecha) AS mes,
           SUM(d.cantidad * d.precio_unitario) AS ingresos
    FROM pedidos p
    JOIN detalle_pedido d ON d.id_pedido = p.id_pedido
    WHERE p.estado <> 'cancelado'
    GROUP BY mes
)
SELECT mes,
       ROUND(ingresos, 2) AS ingresos,
       ROUND(100.0 * (ingresos - LAG(ingresos) OVER (ORDER BY mes))
             / LAG(ingresos) OVER (ORDER BY mes), 1) AS crecimiento_pct
FROM mensual
ORDER BY mes;

-- Consulta 5: Clientes que nunca han comprado (LEFT JOIN + IS NULL)
SELECT cl.id_cliente, cl.nombre, cl.ciudad
FROM clientes cl
LEFT JOIN pedidos p ON p.id_cliente = cl.id_cliente
WHERE p.id_pedido IS NULL
ORDER BY cl.id_cliente
LIMIT 10;

-- Consulta 6: Ticket promedio por ciudad con al menos 20 pedidos (HAVING)
WITH tickets AS (
    SELECT p.id_pedido, p.id_cliente, SUM(d.cantidad * d.precio_unitario) AS ticket
    FROM pedidos p
    JOIN detalle_pedido d ON d.id_pedido = p.id_pedido
    WHERE p.estado <> 'cancelado'
    GROUP BY p.id_pedido
)
SELECT cl.ciudad, COUNT(*) AS pedidos, ROUND(AVG(t.ticket), 2) AS ticket_promedio
FROM tickets t
JOIN clientes cl ON cl.id_cliente = t.id_cliente
GROUP BY cl.ciudad
HAVING COUNT(*) >= 20
ORDER BY ticket_promedio DESC;
