class Empleado:
    def __init__(self, nombre, salario, cargo):
        self.nombre = nombre
        self.salario = salario
        self.cargo = cargo

    def mostrar_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Cargo: {self.cargo}")
        print(f"Salario: ${self.salario}")


class Gerente(Empleado):
    def calcular_aumento(self):
        return self.salario * 0.20


class EmpleadoTemporal(Empleado):
    def calcular_aumento(self):
        return self.salario * 0.10
