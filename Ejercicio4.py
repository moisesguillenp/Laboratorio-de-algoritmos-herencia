from datetime import date

class Producto:
    def __init__(self, nombre, precio, fecha_vencimiento):
        self.nombre = nombre
        self.precio = precio
        self.fecha_vencimiento = fecha_vencimiento


class ProductoAlimenticio(Producto):
    def aplicar_descuento(self):
        dias_restantes = (self.fecha_vencimiento - date.today()).days

        if dias_restantes <= 7:
            return self.precio * 0.80
        return self.precio


class ProductoElectronico(Producto):
    def aplicar_descuento(self):
        return self.precio * 0.90
