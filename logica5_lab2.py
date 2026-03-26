#logica:si el usuario compra mas de 3 articulos,e,lenvio es gratis.
import math as m
#declarar datos de entrada
articulos=0
#leer datos de entrada
articulos=float(input("¿cuantos articulos llevas en tu carrito?"))
if articulos>3:
    print("¡tu articulo es gratis por la promocios de columen!")
    print(f"Procesando orden de {articulos:.0f}piezas...")