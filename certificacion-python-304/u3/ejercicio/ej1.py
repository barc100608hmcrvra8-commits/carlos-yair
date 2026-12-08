#solicitamos el dato cliente 
cl = input("nombre: ").strip()
#solicitamos el dato cantidadd
ca = int(input("cantidad: "))
#solicitamos el dato precio
pr = float(input("precio por unidad: "))
#calcular el subtotal 
to=ca*pr
print(f"{cl}|subtotal|{to:.2f}")