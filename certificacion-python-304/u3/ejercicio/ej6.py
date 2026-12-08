with open("asistentes.txt","r", encoding="utf-8") as archivo:
    #lee solo la primera linea
    p = archivo.readline()
    print("primera linea: ",repr(p))
    #lee todo lo que queda y lo devuelve en ujna sola cadena
    r = archivo.read()
    print("texto restante: ", repr(r))
    #el cursor ya esta al final del archivo
    print("lectura al final: ", repr(archivo.readline()))
    #regresar el cursor al inicio para leer otra vez.
    archivo.seek(0)
    #recorre las lineas una por una
    for linea in archivo:
        print(linea.rstrip("\n"))