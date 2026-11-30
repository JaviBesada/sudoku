
def es_cuadrada(sudoku):
    numero_filas = len(sudoku)  
    for fila in range(numero_filas):  
        if len(sudoku[fila]) != numero_filas:  
            return False  
    return True  
