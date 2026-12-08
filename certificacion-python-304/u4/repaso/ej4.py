def cm_a_m(cm):
    try:
        valor = float(cm)
    except ValueError:
        print("Aviso: medida inválida, por favor ingresa un número.")
    else:
        metros = valor / 100
        print(f"Medida: {metros} m")
    finally:
        print("Proceso de conversión finalizado.\n")

cm_a_m(250)
cm_a_m("dos")