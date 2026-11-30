
def columna_correcta(sudoku):
    for i in range(len(sudoku)):
        numeros_vistos = []
        for fila in sudoku:
            numero = fila[i]
            if numero in numeros_vistos:
                return False
            numeros_vistos.append(numero)
    return True
