t=input("divisor de 12: ")
try:
    print(12/int(t))
except ValueError:
    print("introduce solo enteros")
except ZeroDivisionError:
    print("no se puede dividir entre 0")
