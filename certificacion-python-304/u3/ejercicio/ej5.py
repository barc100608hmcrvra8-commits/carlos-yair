#ejemplo con x crear un arcivo nuevo si ya existe genera un error
try:
    with open("asistentes.txt","x", encoding="utf-8") as archivo:
        archivo.write("hola queridos alumnos del 304  \n")
        archivo.write("es un placer programar con ustedes ")
        print ("archivo creado")
except FileExistsError:
    print("ya existe el archivo")