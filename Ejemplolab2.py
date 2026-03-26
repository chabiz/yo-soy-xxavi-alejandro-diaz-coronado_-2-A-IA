#edad = aacct-anac
#datos de entrada
anac=0
aact=0
#datos de salida
edad=0
#leer datos de entrada
aact=int(input("dame el año actual :"))
anac=int(input("dame el año de nacimiento"))
#procesos
edad = aact-anac
if edad>=18:
    print(f"tu edad es {edad} y eres mayor de edad")
if edad<=18:
    print(f"tu edad es:{edad}")