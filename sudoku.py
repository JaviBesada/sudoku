





if __name__ == "__main__":
    # casos test check sudoku
    print("CHECK SUDOKU")
    print(check_sudoku(incorrecto1))  # >>> False
    print(check_sudoku(correcto))  # >>> True
    print(check_sudoku(incorrecto2))  # >>> False
    print(check_sudoku(incorrecto3))  # >>> False
    print(check_sudoku(incorrecto4))  # >>> False
    print(check_sudoku(incorrecto5))  # >>> False
    print(check_sudoku(incorrecto6))  # >>> False
    print("-------------------")
    # casos test es_cuadrada
    print("ES CUADRADA")
    print(es_cuadrada(incorrecto1))  # >>> True
    print(es_cuadrada(correcto))  # >>> True
    print(es_cuadrada(incorrecto2))  # >>> True
    print(es_cuadrada(incorrecto3))  # >>> True
    print(es_cuadrada(incorrecto4))  # >>> True
    print(es_cuadrada(incorrecto5))  # >>> True
    print(es_cuadrada(incorrecto6))  # >>> False

    # casos test son_entero

    print("-------------------")
    print("SON ENTEROS")
    print(son_enteros(incorrecto1))  # >>> True
    print(son_enteros(correcto))  # >>> True
    print(son_enteros(incorrecto2))  # >>> True
    print(son_enteros(incorrecto3))  # >>> True
    print(son_enteros(incorrecto4))  # >>> False
    print(son_enteros(incorrecto5))  # >>> False
    print(son_enteros(incorrecto6))  # >>> True

    # casos test fila_correcta
    print("-------------------")
    print("FILA CORRECTA")
    print(fila_correcta(incorrecto1))  # >>> True
    print(fila_correcta(correcto))  # >>> True
    print(fila_correcta(incorrecto2))  # >>> True
    print(fila_correcta(incorrecto3))  # >>> True
    print(fila_correcta(incorrecto4))  # >>> False
    print(fila_correcta(incorrecto5))  # >>> False
    print(fila_correcta(incorrecto6))  # >>> True

    # casos test columna_correcta
    print("-------------------")
    print("COLUMNA CORRECTA")
    print(columna_correcta(correcto))  # >>> True
    print(columna_correcta(incorrecto1))  # >>> True
    print(columna_correcta(incorrecto2))  # >>> True
    print(columna_correcta(incorrecto3))  # >>> True
    print(columna_correcta(incorrecto4))  # >>> False
    print(columna_correcta(incorrecto5))  # >>> False
    print(columna_correcta(incorrecto6))  # >>> True

    # casos test rango_correcto

    print("-------------------")
    print("RANGO CORRECTO")
    print(rango_correcto(correcto))     # >>> True
    print(rango_correcto(incorrecto1))  # >>> True
    print(rango_correcto(incorrecto2))  # >>> True
    print(rango_correcto(incorrecto3))  # >>> False
    print(rango_correcto(incorrecto4))  # >>> True
    print(rango_correcto(incorrecto5))  # >>> True
    print(rango_correcto(incorrecto6))  # >>> True
