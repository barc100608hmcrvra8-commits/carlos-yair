a=open("registro.txt","w",encoding="utf-8")
try:
    a.write("inicio de la sesion \n")
finally:
    a.close()
print(a.closed)