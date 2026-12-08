t=input("¿cuantos boletos nesecitas?: ")
try:
    c=int(t)
    print(f"boletos solicitados{c}")
except ValueError:
    print("escribe un numero entero: ")
print("fin")
