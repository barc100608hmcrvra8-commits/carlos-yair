
t=0
ea=0
for e in("12", "doce", "0", "101", "25", "8", "3.5", "1", "100"):
    t=0
    ea=0
    print(f"entrada: {e}")
    try:
        n=int(e)
        print(f"convertido: {n}")
    except ValueError:
        print("no se pudo convertir")
    print("fin")


