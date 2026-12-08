def calificaciones(*ca):
    return sum(ca)/4
a=float(input("ingresa calificacin 1: "))
b=float(input("ingresa calificacin 2: "))
d=float(input("ingresa calificacin 3: "))
c=float(input("ingresa calificacin 4: "))
print(calificaciones(a,b,c,d))