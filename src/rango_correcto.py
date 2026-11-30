def rango_correcto(sudoku):
    for fila in sudoku:                                
        for numero_buscado in range(1, len(sudoku) + 1):   
            if numero_buscado not in fila:             
                return False
    return True                                       
