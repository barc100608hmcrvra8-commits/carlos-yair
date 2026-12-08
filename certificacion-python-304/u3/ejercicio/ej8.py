"""intentar eliminar un archivo y avisa si el archivo existe"""
import os
try:
    #busca el archivo en la carpeta de trabajo
    #e intnta eliminarlo
    os.remove("borrador.txt")
except FileNotFoundError:
    print("el archivo ya no existe")