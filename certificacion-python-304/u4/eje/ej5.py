t=input("numero entero: ")
try:
    n=int(t)
except ValueError:
    print("el dato no es entero")
else:
    print(f"el doble es: {n*2}")