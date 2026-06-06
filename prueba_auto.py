class Automovil:
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
    def encender(self):
        self.encendido = True
        print(f"El {self.marca} {self.modelo} está ahora encendido.")

    def apagar(self):
        self.encendido = False
        print(f"El {self.marca} {self.modelo} está ahora apagado.")

auto1 = Automovil("Chevrolet", "Sail", "Negro")
auto2 = Automovil("Toyota", "Corolla", "Rojo")

print(f"Auto 1: {auto1.marca} {auto1.modelo}, Color: {auto1.color}")
auto1.encender()

print(f"Auto 2: {auto2.marca} {auto2.modelo}, Color: {auto2.color}")
auto2.apagar()