def son_enteros(sudoku):
    for fila in sudoku:
        for num_columna in fila:
            if type(num_columna) != int:
                return False
    return True      