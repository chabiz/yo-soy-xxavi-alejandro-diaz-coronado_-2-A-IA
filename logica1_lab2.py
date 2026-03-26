#logica: 1 solo si tienes 18 o mas, el programa te saluda como adulto.*
import math as m
#declarar datos de entrada
edad=0
#declarar datos de salida
mensaje = "fin del programa"
#leer datos de entrada
edad=float(input("escribe tu edad:"))
#realizar el proceso(IF simple)
if edad>=18:
    print("¡Felicidades! ya puedes tramitir tu INE.")
#mostrar el resultado final
print(mensaje)