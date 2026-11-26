class CentroAcopio:
    def __init__(self, nombre, ciudad, id_centro=None):
        # Entrada: nombre, ciudad, id_centro
        # Proceso: encapsular atributos del centro de acopio
        self.__id = id_centro
        self.__nombre = nombre
        self.__ciudad = ciudad
        # Salida: objeto CentroAcopio creado

    def get_id(self):
        return self.__id

    def set_id(self, valor):
        self.__id = valor

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, valor):
        self.__nombre = valor

    def get_ciudad(self):
        return self.__ciudad

    def set_ciudad(self, valor):
        self.__ciudad = valor


class TipoResiduo:
    def __init__(self, nombre, precio_kg, id_residuo=None):
        # Entrada: nombre, precio_kg, id_residuo
        # Proceso: encapsular atributos del tipo de residuo
        self.__id = id_residuo
        self.__nombre = nombre
        self.__precio_kg = float(precio_kg)
        # Salida: objeto TipoResiduo creado

    def get_id(self):
        return self.__id

    def set_id(self, valor):
        self.__id = valor

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, valor):
        self.__nombre = valor

    def get_precio_kg(self):
        return self.__precio_kg

    def set_precio_kg(self, valor):
        self.__precio_kg = float(valor)


class Recolector:
    def __init__(self, nombre, cedula, id_centro, id_recolector=None):
        # Entrada: nombre, cedula, id_centro, id_recolector
        # Proceso: encapsular atributos del recolector
        self.__id = id_recolector
        self.__nombre = nombre
        self.__cedula = cedula
        self.__id_centro = int(id_centro)
        # Salida: objeto Recolector creado

    def get_id(self):
        return self.__id

    def set_id(self, valor):
        self.__id = valor

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, valor):
        self.__nombre = valor

    def get_cedula(self):
        return self.__cedula

    def set_cedula(self, valor):
        self.__cedula = valor

    def get_id_centro(self):
        return self.__id_centro

    def set_id_centro(self, valor):
        self.__id_centro = int(valor)


class Pesaje:
    def __init__(self, id_recolector, id_residuo, kilos, id_pesaje=None):
        # Entrada: id_recolector, id_residuo, kilos, id_pesaje
        # Proceso: encapsular atributos del pesaje
        self.__id = id_pesaje
        self.__id_recolector = int(id_recolector)
        self.__id_residuo = int(id_residuo)
        self.__kilos = float(kilos)
        # Salida: objeto Pesaje creado

    def get_id(self):
        return self.__id

    def set_id(self, valor):
        self.__id = valor

    def get_id_recolector(self):
        return self.__id_recolector

    def set_id_recolector(self, valor):
        self.__id_recolector = int(valor)

    def get_id_residuo(self):
        return self.__id_residuo

    def set_id_residuo(self, valor):
        self.__id_residuo = int(valor)

    def get_kilos(self):
        return self.__kilos

    def set_kilos(self, valor):
        self.__kilos = float(valor)


class VentaMaterial:
    def __init__(self, fundidora, id_residuo, kilos_vendidos, total_venta, id_venta=None):
        # Entrada: fundidora, id_residuo, kilos_vendidos, total_venta, id_venta
        # Proceso: encapsular atributos de la venta a fundidora
        self.__id = id_venta
        self.__fundidora = fundidora
        self.__id_residuo = int(id_residuo)
        self.__kilos_vendidos = float(kilos_vendidos)
        self.__total_venta = float(total_venta)
        # Salida: objeto VentaMaterial creado

    def get_id(self):
        return self.__id

    def set_id(self, valor):
        self.__id = valor

    def get_fundidora(self):
        return self.__fundidora

    def set_fundidora(self, valor):
        self.__fundidora = valor

    def get_id_residuo(self):
        return self.__id_residuo

    def set_id_residuo(self, valor):
        self.__id_residuo = int(valor)

    def get_kilos_vendidos(self):
        return self.__kilos_vendidos

    def set_kilos_vendidos(self, valor):
        self.__kilos_vendidos = float(valor)

    def get_total_venta(self):
        return self.__total_venta

    def set_total_venta(self, valor):
        self.__total_venta = float(valor)