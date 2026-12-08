def s(a,b):
    return a+b
a = int(input("n1; "))
b = int(input("n2: "))   
su=s(a, b)
print(f"la suma de {a} y {b} es: {su}")
if a == 6 and b == 7:
    print("six seven")
elif su > 10:
    print("la suma pasa de 10")
else:
    print("es menor a 10")