nombre = "Miry"

#print(f"Hola + {nombre} + ¿Como estas?")
def suma(* num):
    suma = sum(num)
    return suma

print(suma(2,5,6), (f"Hola {nombre} ¿Como estas?"))