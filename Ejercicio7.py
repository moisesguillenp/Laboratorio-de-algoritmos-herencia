class Transporte:
    def __init__(self, capacidad, velocidad_maxima):
        self.capacidad = capacidad
        self.velocidad_maxima = velocidad_maxima


class Avion(Transporte):
    def calcular_tiempo_viaje(self, distancia):
        return distancia / self.velocidad_maxima


class Barco(Transporte):
    def calcular_tiempo_viaje(self, distancia):
        return distancia / self.velocidad_maxima
