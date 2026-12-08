with open("datos.txt","r", encoding="utf-8") as archivo:
    
    r = archivo.read()
    print("texto restante: ", repr(r))
    #el cursor ya esta al final del archivo
    print("lectura al final: ", repr(archivo.readline()))
    #regresar el cursor al inicio para leer otra vez.
    archivo.seek(0)
    #recorre las lineas una por una
    for linea in archivo:
        print(linea.rstrip("\n"))