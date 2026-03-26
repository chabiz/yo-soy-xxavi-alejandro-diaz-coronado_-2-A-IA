#logica:Evalua si los puntos obtenidos son suficientes para pasar
import math as m
#declarar datos de entrada
puntos=0
#leer datos de entrada
puntos=float(input("Puntos obtenidos en la prueba(0-100):"))
if puntos>=80:
    print("resultado:Apto para liciencia de conducir.")
    #salida
    print(f"Puntuacion registrada:{puntos:.0f}/100")