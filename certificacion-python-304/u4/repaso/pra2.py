for t in("12", "doce"):
    print(f"entrada: {t}")
    try:
        n=int(t)
        print(f"convertido: {n}")
    except ValueError:
        print("no se pudo convertir")
    print("fin")