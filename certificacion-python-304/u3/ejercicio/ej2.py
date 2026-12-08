#guardar el texto "teclado" en variable producto
pro="teclado"
#declaramos precio y le asignamos 83.30
pre=83.30
#declaramos la variable total
to=pre*3
#declaramos la variable descuento
des=0.15
dess=to*des
#mostramos el resultado
print(f"{pro}:${to:.2f}")
#mostramos el resultado en pantalla con f-string y .format
print("{}:${:.2f} |precio con descuento| ${}".format(pro,to,dess))  
print("descuento:",format(des,".0%"))
print("{}:${:.2f}${:.2f}".format(pro,dess))