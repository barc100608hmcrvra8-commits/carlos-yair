def b(c):
    if c <= 0:
        raise ValueError("la cantidad deve ser positiva")
    else:
        return c*60
try:
    print(b(0))
except ValueError as error:
    print(error)
t=b(float(input("ingresa: ")))
print(t)