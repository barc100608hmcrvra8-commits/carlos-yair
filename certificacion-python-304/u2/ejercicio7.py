def v (a,b,c):
    v = (a+b+c)
    return v
def i (v):
    i=(v*0.16)
    return i
def t (v,i):
    t =(v+i)
    return t
a = float(input("ingresa el precio del producto 1: "))
b = float(input("ingresa el precio del producto 2: "))
c = float(input("ingresa el precio del producto 3: "))
n = v(a,b,c)
iv = i(n)
to = t(n,iv)
print(f"venta sin iva es: {n}")
print(f"iva: {iv}")
print(f"precio con ivas es : {to}")