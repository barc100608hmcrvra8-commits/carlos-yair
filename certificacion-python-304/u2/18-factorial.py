#carlos yair bartolo rivera
def fa(n):
    if n < 0:
        raise ValueError("el numero deve ser negativo")
    elif n == 0:
        return 1
    else:
        return n*fa(n-1)
try:
    fa(-3)
except ValueError as e:
    print("ocurrio un error")
print(fa(0))
print(fa(1))