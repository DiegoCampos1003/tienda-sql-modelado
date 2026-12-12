"""Crea tienda.db, carga los CSV y ejecuta las consultas de sql/02_consultas.sql"""
import csv
import re
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DB = RAIZ / "tienda.db"
TABLAS = ["categorias", "clientes", "productos", "pedidos", "detalle_pedido"]


def cargar(con):
    con.executescript((RAIZ / "sql" / "01_esquema.sql").read_text(encoding="utf-8"))
    for t in TABLAS:
        with open(RAIZ / "data" / f"{t}.csv", encoding="utf-8") as f:
            r = csv.reader(f)
            cols = next(r)
            marcas = ",".join("?" * len(cols))
            con.executemany(f"INSERT INTO {t} ({','.join(cols)}) VALUES ({marcas})", r)
    con.commit()


def consultas():
    texto = (RAIZ / "sql" / "02_consultas.sql").read_text(encoding="utf-8")
    bloques = re.split(r"(?m)^-- (Consulta \d+:.*)$", texto)
    return list(zip(bloques[1::2], bloques[2::2]))


def main():
    if not (RAIZ / "data" / "pedidos.csv").exists():
        raise SystemExit("Faltan datos. Ejecuta primero: python src/generar_datos.py")
    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    cargar(con)
    for t in TABLAS:
        n = con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        print(f"{t}: {n} filas")
    for titulo, sql in consultas():
        cur = con.execute(sql)
        print(f"\n== {titulo} ==")
        print(" | ".join(c[0] for c in cur.description))
        for fila in cur.fetchall():
            print(" | ".join(str(x) for x in fila))
    con.close()


if __name__ == "__main__":
    main()
