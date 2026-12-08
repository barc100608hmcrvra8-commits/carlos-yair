#emily aketzalli morales ramrez

def fa(n1,n2,n3):
    p=(n1+n2+n3)/3

    if p > 10:
        raise ValueError("el numero deve ser negativo")
    return p

n1=( float(input("ingresa tu promedio 1: ")))
n2=( float(input("ingresa tu promedio 2: ")))
n3=(float(input("ingresa tu promedio 3: ")))

print(fa(n1,n2,n3))
 
























