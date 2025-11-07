producto = 2000
total = ""
precio_normal= producto * total
precio30 = precio_normal * int (0.85)
precio10 = precio_normal * int (0.90)

costo_de_envio = 5000

total = int(input("cuantos productos desea levar?"))
total = ""

if total >=30:
    
    print(f"su producto tiene un descuento del 30% el valor final seria {precio30} ")
elif total >=10:
    
    print(f"su producto tiene un descuento del 10% el valor final seria {precio10} ")

else:
    print(f"el valor del producto es de {precio_normal}")    



  