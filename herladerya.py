sabores = {
    "chocolate": 4000,
    "vainilla": 3500
}
eleccion_sabor = ""
toping = 1000
total = ""
toping_desicion = ""

print("=====Bienvenido a heladeria======")

eleccion_sabor = input("que sabor deseas?\nchocolate\nvainilla:\n  ")
if eleccion_sabor not in sabores: 
 print("ese sabor no es valido")
else:
 toping_desicion = input("desea agregar un toping?\nS/N\n")
 if toping_desicion == "S".lower():
  print(f"su sabor es {eleccion_sabor} y el total es {sabores[eleccion_sabor] + toping}")
 else:
  print(f"su sabor es {eleccion_sabor}  y el total es {sabores[eleccion_sabor]}")
