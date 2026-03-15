from modelos.vehiculo import Vehiculo

class GarajeServicio:
    def __init__(self):
        self.vehiculos = []

    def registrar_vehiculo(self, placa, marca, propietario):
        if placa and marca and propietario:
            nuevo_vehiculo = Vehiculo(placa, marca, propietario)
            self.vehiculos.append(nuevo_vehiculo)
            return True
        return False

    def obtener_todos(self):
        return self.vehiculos