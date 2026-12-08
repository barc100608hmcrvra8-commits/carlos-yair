def r(to,te):
    try:
        return to/int(te)
    except ValueError as error:
        print(f"escribe en entero ({error})")
    except ZeroDivisionError:
        print("deve haber almenos una persona")
    return None

for e in ("20", "cero" ,"5"):
    print(r(12,e))