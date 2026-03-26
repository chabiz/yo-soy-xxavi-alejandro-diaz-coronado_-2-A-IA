#logica 3 descuento de cliente frecuente:si la compra supera los $500,se avisara al usuario que gano un cupon.
import math as m
#delcarar datos de entrada
compra=0
#leer los datos de entrada
compra=float(input("total de la compra:"))
#Realizar el proceso
if compra>500:
    print("¡Felicidades! Ganaste un cupon del 10% para tu siguiente visita.")
    #salida
    print(f"Monto a pagar en caja:${compra:.2f}")