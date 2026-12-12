"""Genera datos sintéticos reproducibles (semilla fija) en ./data/*.csv"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)
DATA = Path(__file__).resolve().parent.parent / "data"
DATA.mkdir(exist_ok=True)

CATEGORIAS = ["Electrónica", "Hogar", "Deportes", "Libros", "Moda"]
PRODUCTOS = {
    "Electrónica": [("Audífonos Bluetooth", 799), ("Cargador USB-C", 249), ("Teclado mecánico", 1299), ("Mouse inalámbrico", 449), ("Bocina portátil", 899), ("Webcam HD", 699), ("Power bank", 599), ("Smartwatch", 1899)],
    "Hogar": [("Lámpara LED", 329), ("Juego de sábanas", 599), ("Cafetera", 1099), ("Organizador", 199), ("Licuadora", 849), ("Set de cuchillos", 749), ("Cojín decorativo", 159), ("Aspiradora", 2299)],
    "Deportes": [("Tapete de yoga", 349), ("Mancuernas 5kg", 499), ("Balón de fútbol", 299), ("Cuerda para saltar", 129), ("Botella térmica", 279), ("Banda elástica", 189), ("Mochila deportiva", 549), ("Guantes de gimnasio", 229)],
    "Libros": [("Estadística básica", 389), ("SQL en la práctica", 459), ("Python para datos", 499), ("Historia de México", 329), ("Novela policiaca", 249), ("Finanzas personales", 299), ("Diseño de bases de datos", 519), ("Ciencia de datos", 559)],
    "Moda": [("Playera básica", 199), ("Jeans", 699), ("Sudadera", 599), ("Tenis urbanos", 1199), ("Gorra", 179), ("Chamarra", 1399), ("Calcetines (3 pares)", 149), ("Bufanda", 249)],
}
NOMBRES = ["Ana", "Luis", "María", "Carlos", "Sofía", "Jorge", "Laura", "Diego", "Valeria", "Pedro", "Fernanda", "Ricardo", "Daniela", "Andrés", "Camila", "Héctor"]
APELLIDOS = ["García", "Hernández", "López", "Martínez", "González", "Pérez", "Sánchez", "Ramírez", "Torres", "Flores", "Rivera", "Gómez"]
CIUDADES = ["CDMX", "Guadalajara", "Monterrey", "Puebla", "Querétaro", "Mérida"]
ESTADOS = ["pagado", "enviado", "entregado", "entregado", "entregado", "cancelado"]


def escribir(nombre, encabezado, filas):
    with open(DATA / nombre, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(encabezado)
        w.writerows(filas)


def main():
    escribir("categorias.csv", ["id_categoria", "nombre"], list(enumerate(CATEGORIAS, 1)))

    productos, pid = [], 1
    for idc, cat in enumerate(CATEGORIAS, 1):
        for nombre, precio in PRODUCTOS[cat]:
            productos.append((pid, nombre, idc, precio, random.randint(10, 200)))
            pid += 1
    escribir("productos.csv", ["id_producto", "nombre", "id_categoria", "precio", "stock"], productos)

    clientes = []
    for i in range(1, 201):
        nom = f"{random.choice(NOMBRES)} {random.choice(APELLIDOS)}"
        reg = date(2023, 1, 1) + timedelta(days=random.randint(0, 600))
        clientes.append((i, nom, f"cliente{i}@correo.com", random.choice(CIUDADES), reg.isoformat()))
    escribir("clientes.csv", ["id_cliente", "nombre", "email", "ciudad", "fecha_registro"], clientes)

    pedidos, detalle = [], []
    # ~15% de los clientes (los últimos 30) nunca compran
    for idp in range(1, 1201):
        idc = random.randint(1, 170)
        reg = date.fromisoformat(clientes[idc - 1][4])
        f = reg + timedelta(days=random.randint(0, 400))
        pedidos.append((idp, idc, min(f, date(2025, 12, 31)).isoformat(), random.choice(ESTADOS)))
        for p in random.sample(productos, random.randint(1, 4)):
            detalle.append((idp, p[0], random.randint(1, 3), p[3]))
    escribir("pedidos.csv", ["id_pedido", "id_cliente", "fecha", "estado"], pedidos)
    escribir("detalle_pedido.csv", ["id_pedido", "id_producto", "cantidad", "precio_unitario"], detalle)
    print(f"Datos generados en {DATA}")


if __name__ == "__main__":
    main()
