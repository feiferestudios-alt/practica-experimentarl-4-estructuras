import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)

from connection.conexion import ConexionSQLite
from data.daos import (
    CentroAcopioDAO,
    TipoResiduoDAO,
    RecolectorDAO,
    PesajeDAO,
    VentaMaterialDAO,
)
from app.menus import (
    menu_centros,
    menu_residuos,
    menu_recolectores,
    menu_pesajes,
    menu_ventas,
)


def main():
    db = ConexionSQLite("ecometal.db")
    dao_centros = CentroAcopioDAO(db)
    dao_residuos = TipoResiduoDAO(db)
    dao_recolectores = RecolectorDAO(db)
    dao_pesajes = PesajeDAO(db)
    dao_ventas = VentaMaterialDAO(db)

    while True:
        print("\n=== ECOMETAL - RECICLAJE INDUSTRIAL ===")
        print("1. Centros de acopio")
        print("2. Tipos de residuo")
        print("3. Recolectores")
        print("4. Pesajes")
        print("5. Ventas a fundidoras")
        print("6. Salir")

        opcion = input("Seleccione una opcion (1-6): ").strip()

        if opcion == "1":
            menu_centros(dao_centros, RAIZ)
        elif opcion == "2":
            menu_residuos(dao_residuos, RAIZ)
        elif opcion == "3":
            menu_recolectores(dao_recolectores, RAIZ)
        elif opcion == "4":
            menu_pesajes(dao_pesajes, RAIZ)
        elif opcion == "5":
            menu_ventas(dao_ventas, RAIZ)
        elif opcion == "6":
            print("Saliendo de EcoMetal...")
            break
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()