class Vehiculo:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año

    def mostrar_info(self):
        print(f"{self.marca} {self.modelo} ({self.año})")


class Automovil(Vehiculo):
    def calcular_eficiencia(self):
        return 15

    def combustible_necesario(self, distancia):
        return distancia / self.calcular_eficiencia()


class Motocicleta(Vehiculo):
    def calcular_eficiencia(self):
        return 30

    def combustible_necesario(self, distancia):
        return distancia / self.calcular_eficiencia()
