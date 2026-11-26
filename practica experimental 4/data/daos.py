class CentroAcopioDAO:
    def __init__(self, conexion_db):
        # Entrada: conexion_db
        # Proceso: guardar referencia a la base de datos
        self.db = conexion_db

    def insertar(self, centro):
        # Entrada: objeto CentroAcopio
        # Proceso: insertar registro en centros_acopio
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO centros_acopio (nombre, ciudad) VALUES (?, ?)",
            (centro.get_nombre(), centro.get_ciudad())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def listar(self):
        # Entrada: ninguna
        # Proceso: consultar todos los centros de acopio
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, ciudad FROM centros_acopio")
        filas = cursor.fetchall()
        cursor.close()
        conn.close()
        # Salida: lista de registros
        return filas

    def buscar_por_id(self, id_centro):
        # Entrada: id_centro
        # Proceso: buscar centro por id
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, ciudad FROM centros_acopio WHERE id = ?", (id_centro,))
        fila = cursor.fetchone()
        cursor.close()
        conn.close()
        # Salida: registro encontrado o None
        return fila

    def actualizar(self, centro):
        # Entrada: objeto CentroAcopio con id
        # Proceso: actualizar datos del centro
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE centros_acopio SET nombre = ?, ciudad = ? WHERE id = ?",
            (centro.get_nombre(), centro.get_ciudad(), centro.get_id())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def eliminar(self, id_centro):
        # Entrada: id_centro
        # Proceso: eliminar centro por id
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM centros_acopio WHERE id = ?", (id_centro,))
        conn.commit()
        cursor.close()
        conn.close()


class TipoResiduoDAO:
    def __init__(self, conexion_db):
        self.db = conexion_db

    def insertar(self, residuo):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO tipos_residuo (nombre, precio_kg) VALUES (?, ?)",
            (residuo.get_nombre(), residuo.get_precio_kg())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def listar(self):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, precio_kg FROM tipos_residuo")
        filas = cursor.fetchall()
        cursor.close()
        conn.close()
        return filas

    def buscar_por_id(self, id_residuo):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, precio_kg FROM tipos_residuo WHERE id = ?", (id_residuo,))
        fila = cursor.fetchone()
        cursor.close()
        conn.close()
        return fila

    def actualizar(self, residuo):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE tipos_residuo SET nombre = ?, precio_kg = ? WHERE id = ?",
            (residuo.get_nombre(), residuo.get_precio_kg(), residuo.get_id())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def eliminar(self, id_residuo):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tipos_residuo WHERE id = ?", (id_residuo,))
        conn.commit()
        cursor.close()
        conn.close()


class RecolectorDAO:
    def __init__(self, conexion_db):
        self.db = conexion_db

    def insertar(self, recolector):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO recolectores (nombre, cedula, id_centro) VALUES (?, ?, ?)",
            (recolector.get_nombre(), recolector.get_cedula(), recolector.get_id_centro())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def listar(self):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, cedula, id_centro FROM recolectores")
        filas = cursor.fetchall()
        cursor.close()
        conn.close()
        return filas

    def buscar_por_id(self, id_recolector):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, cedula, id_centro FROM recolectores WHERE id = ?", (id_recolector,))
        fila = cursor.fetchone()
        cursor.close()
        conn.close()
        return fila

    def actualizar(self, recolector):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE recolectores SET nombre = ?, cedula = ?, id_centro = ? WHERE id = ?",
            (recolector.get_nombre(), recolector.get_cedula(), recolector.get_id_centro(), recolector.get_id())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def eliminar(self, id_recolector):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM recolectores WHERE id = ?", (id_recolector,))
        conn.commit()
        cursor.close()
        conn.close()


class PesajeDAO:
    def __init__(self, conexion_db):
        self.db = conexion_db

    def insertar(self, pesaje):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO pesajes (id_recolector, id_residuo, kilos) VALUES (?, ?, ?)",
            (pesaje.get_id_recolector(), pesaje.get_id_residuo(), pesaje.get_kilos())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def listar(self):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, id_recolector, id_residuo, kilos FROM pesajes")
        filas = cursor.fetchall()
        cursor.close()
        conn.close()
        return filas

    def buscar_por_id(self, id_pesaje):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, id_recolector, id_residuo, kilos FROM pesajes WHERE id = ?", (id_pesaje,))
        fila = cursor.fetchone()
        cursor.close()
        conn.close()
        return fila

    def actualizar(self, pesaje):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE pesajes SET id_recolector = ?, id_residuo = ?, kilos = ? WHERE id = ?",
            (pesaje.get_id_recolector(), pesaje.get_id_residuo(), pesaje.get_kilos(), pesaje.get_id())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def eliminar(self, id_pesaje):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM pesajes WHERE id = ?", (id_pesaje,))
        conn.commit()
        cursor.close()
        conn.close()


class VentaMaterialDAO:
    def __init__(self, conexion_db):
        self.db = conexion_db

    def insertar(self, venta):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO ventas_material (fundidora, id_residuo, kilos_vendidos, total_venta) VALUES (?, ?, ?, ?)",
            (venta.get_fundidora(), venta.get_id_residuo(), venta.get_kilos_vendidos(), venta.get_total_venta())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def listar(self):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, fundidora, id_residuo, kilos_vendidos, total_venta FROM ventas_material")
        filas = cursor.fetchall()
        cursor.close()
        conn.close()
        return filas

    def buscar_por_id(self, id_venta):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, fundidora, id_residuo, kilos_vendidos, total_venta FROM ventas_material WHERE id = ?",
            (id_venta,)
        )
        fila = cursor.fetchone()
        cursor.close()
        conn.close()
        return fila

    def actualizar(self, venta):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE ventas_material SET fundidora = ?, id_residuo = ?, kilos_vendidos = ?, total_venta = ? WHERE id = ?",
            (venta.get_fundidora(), venta.get_id_residuo(), venta.get_kilos_vendidos(), venta.get_total_venta(), venta.get_id())
        )
        conn.commit()
        cursor.close()
        conn.close()

    def eliminar(self, id_venta):
        conn = self.db.conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM ventas_material WHERE id = ?", (id_venta,))
        conn.commit()
        cursor.close()
        conn.close()


