def u():
    n=input("ingresa tu nombre: ")
    g=(input("ingresa tu grupo: "))
    p=(input("ingresa tu promedio: "))
    try:
        
        with open("datos.txt","x", encoding="utf-8") as archivo:
            archivo.write(f"nombre: {n} \n")
            archivo.write(f"grupo : {g} \n")
            archivo.write(f"promedio: {p} \n")
            print ("archivo creado")
    except FileExistsError:
        print("ya existe el archivo")
def l():
    with open("datos.txt","r", encoding="utf-8") as archivo:
        archivo.seek(0)
        for linea in archivo:
            print(linea.rstrip("\n"))
print("1.crear archivo")
print("2.leer archivo")
o=int(input("introduce tu opcion (1/2): "))
if o != 1 or 2:
    print("error: ingresa un la opcion una o dos ")
elif o == 1:
    u()
else:
    l()

