hora = 2000
multa = 5000
cantidad_de_horas = ""

print("=====Parqueadero=====")
print("cuantas horas usaste nuestros parqueaderos?\nRecuerda que el valor de la hora en los parqueaderos es de 2000$ ")
cantidad_de_horas = int(input("ingrese # de horas: "))
if cantidad_de_horas >=5:
    print(f"el valor de uso del parqueadero fue de {cantidad_de_horas * hora + multa}")
else:
    print(f"el valor de uso del parqueadero es de {cantidad_de_horas * hora}")    
