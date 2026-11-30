def check_sudoku(sudoku):
    if (
        es_cuadrada(sudoku)
        and son_enteros(sudoku)
        and fila_correcta(sudoku)
        and columna_correcta(sudoku)
        and rango_correcto(sudoku)
    ):
        return True
    else:
        return False
