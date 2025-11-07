prueba_tecnica= ""
prueba_logica= ""
nota_final = ""

prueba_tecnica = int(input("ingrese su calificacion en la prueba tecnica: "))
prueba_logica = int(input("ingrese su calificacion en la prueba logica: "))

if 0.0<=prueba_logica<=5.0 and 0.0<= prueba_tecnica <= 5.0:
 nota_final = (prueba_tecnica * 0.7) + (prueba_logica * 0.3)
 print(f"su nota final es {nota_final}")
 if nota_final >=3:
    print("Aprobado")
 elif 2<= nota_final <3:
    print("Revision")
 elif nota_final <2:
    print("Reprobado")
else:
    print("calificaciones invalidas")        



