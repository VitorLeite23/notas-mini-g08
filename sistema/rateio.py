def dividir_despesa(total, moradores):
    if moradores <= 0:
        raise ValueError("Número de moradores deve ser maior que zero")
    return total / moradores