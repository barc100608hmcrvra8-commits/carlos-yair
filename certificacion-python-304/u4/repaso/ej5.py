def c(t):
    try:
        return int(t)
    finally:
        print("fin de la conversion")
def procesar_almacen(lista_unidades):
    unidades_validadas = [] 
    for dato in lista_unidades:
        try:
            cantidad = c(dato)
            unidades_validadas.append(cantidad) 
        except ValueError:
            print(f"el codigo q llamo detecto el error con: '{dato}'")  
    total_piezas = sum(unidades_validadas) 
    print("\nCantidades validadas registradas:", unidades_validadas)
    print(f"Total de piezas que ingresaron: {total_piezas}")
entradas = ["8", "ocho", "12", "0", "101", "25", "8", "3.5", "1", "100"]
procesar_almacen(entradas)