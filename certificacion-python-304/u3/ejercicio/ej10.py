import sys
if len(sys.argv) != 3:
    sys.exit("Uso python ej10.py NOMBRE REPETICIONES")
n=sys.argv[1]
r=int(sys.argv[2])
print(f"hola: {n} repeticiones: {r}")
