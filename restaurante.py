menu = 12000
iva = 1.08
bebida = 3000
respuesta = ""
respuesta_bebida = ""

print("========menu==========")
respuesta = input("desea ordenar un menu?\nS/N: ")
if respuesta == "S".lower():
    respuesta_bebida=input(f"el valor del menu es de {menu}. desea ordenar bebida?\n S/N: ")
    if respuesta_bebida == "S".lower():
        print(f"el valor de su menu mas bebida mas el iva es de {(menu + bebida) * iva}")
    else:
        print(f"el valor de su menu mas iva es de {menu * iva}")
else:
    print(" que tenga buen dia, hasta luego")            
