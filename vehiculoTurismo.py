from vehiculo import vehiculoTurismo

class vehiculoTurismo(vehiculoTurismo):
    def __init__(self,marca,modelo,carga = int, matricula = str):
        super().__init__(marca,modelo)
        self.carga = carga
        self.matricula = matricula

    
    def descripcion(self):
        return f"turismo {self.marca} {self.matricula} {self.modelo} con capacidad de carga de {self.carga} Kg."