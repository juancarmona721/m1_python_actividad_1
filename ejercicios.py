pan = int(300)
cantidad = 0
total = 0
descuento = 0
precio_final = 0

print("hola bienvenido a panaderia Don pancho")
print("mas de 20 panes = 10% de descuento\nmas de 50 panes = 20% de descuento")
cantidad = int(input("cuantos panes desea llevar? "))

if cantidad < 0:
    print("dato invalido")

elif cantidad >50:
    total = pan * cantidad
    descuento = total -(total * 0.20)
    print(f"el precio de {cantidad} panes es de {total} y con descuento serian {descuento}")

elif cantidad >20:
    total = pan * cantidad
    descuento = total -(total * 0.10)
    print(f"el precio de {cantidad} panes es de {total} y con descuento serian {descuento}")

else:
    total = pan * cantidad
    print(f"el total de {cantidad} panes es de {total} y no aplica descuento")
        
    
        
    
        
    
    
    


