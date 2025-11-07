libro = 25000
nombre_cupon = "LIBRO10"
cupon = 0.90
estudiante = ""
respuesta_cupon = ""
ingresar_cupon = ""
total_cupon_estudiante = 0.75

estudiante = input("eres estudiante?\nS/N: ")
if estudiante == "S".lower():
    respuesta_cupon = input("tienes cupon de descuento?\nS/N: ")
    if respuesta_cupon == "S".lower():
     ingresar_cupon = input("ingrese el nombre del cupon: ")
    if nombre_cupon == ingresar_cupon:
        print(f"el valor de tu libro es de {libro * total_cupon_estudiante}")
else:
   print(f"el valor de su libro es {libro}")
           





         
