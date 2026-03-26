#logica si la temperatura sube de 100 grados,se activa una alarma de seguridad.
import math as m
#declarar datos de entrada
temp=0
#leer los datos de entrada
temp=float(input("Grados centigrados de la caldera:"))
#realizar el proceso
if temp>=100:
    print("Alerta:presion critica,apagando sistema....")
    #salida
    print(f"Estado del sensor.{temp:.2f}grados.")