def h(m):
    return m/60
try:
    m=int(input("minutos: "))
    
except ValueError:
    print("solo ingresa numeros enteros")
else:
    r=m%60
    if m < 60:
        print (f"son las 0 con {r} minutos ")
    else:
        print(f"son las {h(m):.0f} con {r} minutos ")
finally:
    print("===FIN DEL PROGRAMA===")