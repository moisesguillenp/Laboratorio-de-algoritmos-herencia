class Instrumento:
    def __init__(self, nombre, material):
        self.nombre = nombre
        self.material = material

    def tipo_sonido(self):
        print("Produce sonido musical")


class Guitarra(Instrumento):
    def tocar_nota(self, nota):
        print(f"Guitarra tocando: {nota}")


class Piano(Instrumento):
    def tocar_nota(self, nota):
        print(f"Piano tocando: {nota}")
