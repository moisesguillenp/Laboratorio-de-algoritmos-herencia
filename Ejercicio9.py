class Pago:
    def __init__(self, monto, fecha):
        self.monto = monto
        self.fecha = fecha

    def mostrar_detalles(self):
        print(f"Monto: ${self.monto}")
        print(f"Fecha: {self.fecha}")


class PagoTarjeta(Pago):
    def procesar_pago(self):
        print("Pago procesado con tarjeta.")

    def generar_recibo(self):
        print(f"Recibo tarjeta - ${self.monto}")


class PagoPayPal(Pago):
    def procesar_pago(self):
        print("Pago procesado con PayPal.")

    def generar_recibo(self):
        print(f"Recibo PayPal - ${self.monto}")
