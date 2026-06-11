class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar_detalles(self):
        print(f"Animal: {self.nombre}")

    def emitir_sonido(self):
        pass


class Perro(Animal):
    def emitir_sonido(self):
        print("Guau Guau")


class Gato(Animal):
    def emitir_sonido(self):
        print("Miau Miau")
