import os
from model.entidades import (
    CentroAcopio,
    TipoResiduo,
    Recolector,
    Pesaje,
    VentaMaterial,
)
from reporte_pdf import exportar_tabla_pdf


def menu_centros(dao, carpeta_pdf):
    while True:
        print("\n--- CENTROS DE ACOPIO ---")
        print("1. Nuevo / Guardar")
        print("2. Consultar (Listar y buscar por ID)")
        print("3. Actualizar")
        print("4. Eliminar")
        print("5. Exportar tabla a PDF")
        print("0. Volver")
        op = input("Opcion: ").strip()

        if op == "1":
            nombre = input("Nombre del centro: ")
            ciudad = input("Ciudad: ")
            dao.insertar(CentroAcopio(nombre, ciudad))
            print("Centro guardado.")
        elif op == "2":
            print("Listado:", dao.listar())
            id_buscar = input("ID a consultar (Enter para omitir): ").strip()
            if id_buscar.isdigit():
                print("Resultado:", dao.buscar_por_id(int(id_buscar)))
        elif op == "3":
            id_c = int(input("ID a actualizar: "))
            nombre = input("Nuevo nombre: ")
            ciudad = input("Nueva ciudad: ")
            dao.actualizar(CentroAcopio(nombre, ciudad, id_c))
            print("Centro actualizado.")
        elif op == "4":
            id_c = int(input("ID a eliminar: "))
            dao.eliminar(id_c)
            print("Centro eliminado.")
        elif op == "5":
            ruta = os.path.join(carpeta_pdf, "centros_acopio.pdf")
            exportar_tabla_pdf(
                "Centros de Acopio", ["ID", "Nombre", "Ciudad"], dao.listar(), ruta
            )
            print("PDF generado en:", ruta)
        elif op == "0":
            break
        else:
            print("Opcion no valida.")


def menu_residuos(dao, carpeta_pdf):
    while True:
        print("\n--- TIPOS DE RESIDUO ---")
        print("1. Nuevo / Guardar")
        print("2. Consultar (Listar y buscar por ID)")
        print("3. Actualizar")
        print("4. Eliminar")
        print("5. Exportar tabla a PDF")
        print("0. Volver")
        op = input("Opcion: ").strip()

        if op == "1":
            nombre = input("Nombre del residuo: ")
            precio = float(input("Precio por kg ($): "))
            dao.insertar(TipoResiduo(nombre, precio))
            print("Residuo guardado.")
        elif op == "2":
            print("Listado:", dao.listar())
            id_buscar = input("ID a consultar (Enter para omitir): ").strip()
            if id_buscar.isdigit():
                print("Resultado:", dao.buscar_por_id(int(id_buscar)))
        elif op == "3":
            id_r = int(input("ID a actualizar: "))
            nombre = input("Nuevo nombre: ")
            precio = float(input("Nuevo precio por kg ($): "))
            dao.actualizar(TipoResiduo(nombre, precio, id_r))
            print("Residuo actualizado.")
        elif op == "4":
            id_r = int(input("ID a eliminar: "))
            dao.eliminar(id_r)
            print("Residuo eliminado.")
        elif op == "5":
            ruta = os.path.join(carpeta_pdf, "tipos_residuo.pdf")
            exportar_tabla_pdf(
                "Tipos de Residuo", ["ID", "Nombre", "Precio/Kg"], dao.listar(), ruta
            )
            print("PDF generado en:", ruta)
        elif op == "0":
            break
        else:
            print("Opcion no valida.")


def menu_recolectores(dao, carpeta_pdf):
    while True:
        print("\n--- RECOLECTORES ---")
        print("1. Nuevo / Guardar")
        print("2. Consultar (Listar y buscar por ID)")
        print("3. Actualizar")
        print("4. Eliminar")
        print("5. Exportar tabla a PDF")
        print("0. Volver")
        op = input("Opcion: ").strip()

        if op == "1":
            nombre = input("Nombre: ")
            cedula = input("Cedula: ")
            id_centro = int(input("ID Centro de Acopio: "))
            dao.insertar(Recolector(nombre, cedula, id_centro))
            print("Recolector guardado.")
        elif op == "2":
            print("Listado:", dao.listar())
            id_buscar = input("ID a consultar (Enter para omitir): ").strip()
            if id_buscar.isdigit():
                print("Resultado:", dao.buscar_por_id(int(id_buscar)))
        elif op == "3":
            id_rec = int(input("ID a actualizar: "))
            nombre = input("Nuevo nombre: ")
            cedula = input("Nueva cedula: ")
            id_centro = int(input("Nuevo ID Centro: "))
            dao.actualizar(Recolector(nombre, cedula, id_centro, id_rec))
            print("Recolector actualizado.")
        elif op == "4":
            id_rec = int(input("ID a eliminar: "))
            dao.eliminar(id_rec)
            print("Recolector eliminado.")
        elif op == "5":
            ruta = os.path.join(carpeta_pdf, "recolectores.pdf")
            exportar_tabla_pdf(
                "Recolectores",
                ["ID", "Nombre", "Cedula", "ID Centro"],
                dao.listar(),
                ruta,
            )
            print("PDF generado en:", ruta)
        elif op == "0":
            break
        else:
            print("Opcion no valida.")


def menu_pesajes(dao, carpeta_pdf):
    while True:
        print("\n--- PESAJES ---")
        print("1. Nuevo / Guardar")
        print("2. Consultar (Listar y buscar por ID)")
        print("3. Actualizar")
        print("4. Eliminar")
        print("5. Exportar tabla a PDF")
        print("0. Volver")
        op = input("Opcion: ").strip()

        if op == "1":
            id_rec = int(input("ID Recolector: "))
            id_res = int(input("ID Tipo Residuo: "))
            kilos = float(input("Kilos ingresados: "))
            dao.insertar(Pesaje(id_rec, id_res, kilos))
            print("Pesaje guardado.")
        elif op == "2":
            print("Listado:", dao.listar())
            id_buscar = input("ID a consultar (Enter para omitir): ").strip()
            if id_buscar.isdigit():
                print("Resultado:", dao.buscar_por_id(int(id_buscar)))
        elif op == "3":
            id_p = int(input("ID Pesaje a actualizar: "))
            id_rec = int(input("Nuevo ID Recolector: "))
            id_res = int(input("Nuevo ID Residuo: "))
            kilos = float(input("Nuevos kilos: "))
            dao.actualizar(Pesaje(id_rec, id_res, kilos, id_p))
            print("Pesaje actualizado.")
        elif op == "4":
            id_p = int(input("ID Pesaje a eliminar: "))
            dao.eliminar(id_p)
            print("Pesaje eliminado.")
        elif op == "5":
            ruta = os.path.join(carpeta_pdf, "pesajes.pdf")
            exportar_tabla_pdf(
                "Pesajes",
                ["ID", "ID Recolector", "ID Residuo", "Kilos"],
                dao.listar(),
                ruta,
            )
            print("PDF generado en:", ruta)
        elif op == "0":
            break
        else:
            print("Opcion no valida.")


def menu_ventas(dao, carpeta_pdf):
    while True:
        print("\n--- VENTAS A FUNDIDORAS ---")
        print("1. Nuevo / Guardar")
        print("2. Consultar (Listar y buscar por ID)")
        print("3. Actualizar")
        print("4. Eliminar")
        print("5. Exportar tabla a PDF")
        print("0. Volver")
        op = input("Opcion: ").strip()

        if op == "1":
            fundidora = input("Nombre fundidora: ")
            id_res = int(input("ID Tipo Residuo: "))
            kilos = float(input("Kilos vendidos: "))
            total = float(input("Total venta ($): "))
            dao.insertar(VentaMaterial(fundidora, id_res, kilos, total))
            print("Venta guardada.")
        elif op == "2":
            print("Listado:", dao.listar())
            id_buscar = input("ID a consultar (Enter para omitir): ").strip()
            if id_buscar.isdigit():
                print("Resultado:", dao.buscar_por_id(int(id_buscar)))
        elif op == "3":
            id_v = int(input("ID Venta a actualizar: "))
            fundidora = input("Nueva fundidora: ")
            id_res = int(input("Nuevo ID Residuo: "))
            kilos = float(input("Nuevos kilos vendidos: "))
            total = float(input("Nuevo total venta ($): "))
            dao.actualizar(VentaMaterial(fundidora, id_res, kilos, total, id_v))
            print("Venta actualizada.")
        elif op == "4":
            id_v = int(input("ID Venta a eliminar: "))
            dao.eliminar(id_v)
            print("Venta eliminada.")
        elif op == "5":
            ruta = os.path.join(carpeta_pdf, "ventas_material.pdf")
            exportar_tabla_pdf(
                "Ventas a Fundidoras",
                ["ID", "Fundidora", "ID Residuo", "Kilos", "Total ($)"],
                dao.listar(),
                ruta,
            )
            print("PDF generado en:", ruta)
        elif op == "0":
            break
        else:
            print("Opcion no valida.")