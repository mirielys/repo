nombre = "Miry"

#print(f"Hola + {nombre} + ¿Como estas?")
def suma(* num):
    return sum(num)

print(suma(2,5,6), (f"Hola {nombre}"))