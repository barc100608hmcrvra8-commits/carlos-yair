def procesar_almacen(lista_unidades):
    unidades_validadas = []   
    for dato in lista_unidades:
        try:
            cantidad = procesar_almacen(dato)
            unidades_validadas.append(cantidad)  
        except ValueError:
            print(f"el codigo q llamo detecto el error con: '{dato}'")        
    total_piezas = sum(unidades_validadas)   
    print("\nCantidades validadas registradas:", unidades_validadas)
    print(f"Total de piezas que ingresaron: {total_piezas}")
entradas = ["8", "ocho", "12", "cinco", "20"]
procesar_almacen(entradas)