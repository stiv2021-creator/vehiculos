from vehiculo import vehiculo
from vehiculoTurismo import vehiculoTurismo 

carro1 = vehiculo("acb235", "mazda", "cx30")

print("normal")
print(carro1.get_matricula(), carro1.get_marca(), carro1.get_modelo())
print("-" * 40)

carroT2 = vehiculoTurismo("chevrolet", "captiva", "100", "nenqon34" )

print("turismo")
print(carroT2.descripcion())