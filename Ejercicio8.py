class Tienda:
    def __init__(self, nombre):
        self.nombre = nombre
        self.inventario = []
        self.ventas = 0

    def agregar_producto(self, producto):
        self.inventario.append(producto)

    def eliminar_producto(self, producto):
        if producto in self.inventario:
            self.inventario.remove(producto)

    def mostrar_info(self):
        print(f"Tienda: {self.nombre}")
        print("Inventario:", self.inventario)

    def calcular_ventas(self):
        return self.ventas


class TiendaRopa(Tienda):
    pass


class TiendaElectronica(Tienda):
    pass
