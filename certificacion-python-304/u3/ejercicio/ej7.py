"""demuestra comoo crear, verificar y eliminar un archivo de prueba"""
import os
from tempfile import TemporaryDirectory
#crear una carpeta temporal que se limpia al salir del bloque with
with TemporaryDirectory() as c:
    #construye la ruta de borrador.txt dentro de la carpeta temporal
    r=os.path.join(c,"borrador.txt")
    #el modo x crea un archivo nuevo y evita sobre escribirlos 
    with open(r,"x",encoding="utf-8") as archivo:
        archivo.write("prueba de eliminacion")
    #exist() prueba si la ruta existes isfile() comprueba si el archivo existe
    print("existes", os.path.exists(r))
    print("es archivo", os.path.isfile(r))
    #el bloque with open() ya cerro el arhivo ahora ya se puede eliminar
    os.remove(r)
    print("aun existe", os.path.exists(r))
    