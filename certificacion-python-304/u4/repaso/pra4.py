def mt(t):
    try:
        g=float(t)
    except ValueError:
        print("temperatura invalida")
    else:
        print(f"temperatura: {g:.2f} °c")

mt("22.5")
mt("friito sabroson")