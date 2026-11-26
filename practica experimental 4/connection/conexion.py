import sqlite3
import os


class ConexionSQLite:
    def __init__(self, nombre_bd="ecometal.db"):
        # Entrada: nombre_bd (nombre del archivo de base de datos)
        # Proceso: ubicar la carpeta principal del proyecto y crear las tablas si no existen
        carpeta_raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.__ruta_bd = os.path.join(carpeta_raiz, nombre_bd)
        self.crear_tablas()
        # Salida: objeto ConexionSQLite listo para usar

    def get_ruta_bd(self):
        return self.__ruta_bd

    def conectar(self):
        # Entrada: ninguna
        # Proceso: abrir conexion a SQLite y activar claves foraneas
        conexion = sqlite3.connect(self.__ruta_bd)
        conexion.execute("PRAGMA foreign_keys = ON;")
        # Salida: objeto conexion activo
        return conexion

    def crear_tablas(self):
        # Entrada: ninguna
        # Proceso: crear las 5 tablas del sistema EcoMetal
        conexion = self.conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS centros_acopio (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                ciudad TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tipos_residuo (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio_kg REAL NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS recolectores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                cedula TEXT NOT NULL,
                id_centro INTEGER NOT NULL,
                FOREIGN KEY (id_centro) REFERENCES centros_acopio(id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS pesajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                id_recolector INTEGER NOT NULL,
                id_residuo INTEGER NOT NULL,
                kilos REAL NOT NULL,
                FOREIGN KEY (id_recolector) REFERENCES recolectores(id),
                FOREIGN KEY (id_residuo) REFERENCES tipos_residuo(id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ventas_material (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fundidora TEXT NOT NULL,
                id_residuo INTEGER NOT NULL,
                kilos_vendidos REAL NOT NULL,
                total_venta REAL NOT NULL,
                FOREIGN KEY (id_residuo) REFERENCES tipos_residuo(id)
            )
        """)

        conexion.commit()
        cursor.close()
        conexion.close()
        # Salida: 5 tablas creadas en ecometal.db
