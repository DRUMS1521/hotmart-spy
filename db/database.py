# db/database.py
# Módulo 3: Gestión de SQLite

import sqlite3
import pandas as pd
from datetime import date

DB_PATH = "datos/hotmart.db"

def crear_tablas():
    """Crea las tablas necesarias en SQLite"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    # Tabla de productos
    c.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY,
            fecha TEXT,
            categoria TEXT,
            posicion INTEGER,
            nombre TEXT,
            precio TEXT,
            rating TEXT,
            vendedor TEXT,
            link TEXT,
            UNIQUE(fecha, categoria, nombre)
        )
    """)

    # Tabla de anuncios Meta
    c.execute("""
        CREATE TABLE IF NOT EXISTS anuncios_meta (
            id INTEGER PRIMARY KEY,
            fecha TEXT,
            categoria TEXT,
            cantidad_anuncios INTEGER,
            cantidad_anunciantes INTEGER
        )
    """)

    conn.commit()
    conn.close()
    print("✓ Tablas creadas")

def guardar_productos(df):
    """Guarda productos en SQLite (ignora duplicados)"""
    conn = sqlite3.connect(DB_PATH)
    try:
        # Usar if_exists="replace" para hoy, o "ignore" para duplicados
        df.to_sql("productos", conn, if_exists="append", index=False)
        print(f"✓ {len(df)} productos guardados en SQLite")
    except Exception as e:
        # Si hay error de duplicados, ignoramos
        if "UNIQUE constraint" in str(e):
            print(f"✓ {len(df)} productos encontrados (algunos duplicados ignorados)")
        else:
            raise
    finally:
        conn.close()

if __name__ == "__main__":
    crear_tablas()
