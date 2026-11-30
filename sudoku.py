





if __name__ == "__main__":
    # casos test check sudoku
    assert check_sudoku(incorrecto1) is False
    assert check_sudoku(correcto) is True
    assert check_sudoku(incorrecto2) is False
    assert check_sudoku(incorrecto3) is False
    assert check_sudoku(incorrecto4) is False
    assert check_sudoku(incorrecto5) is False
    assert check_sudoku(incorrecto6) is False

    # casos test es_cuadrada
    assert es_cuadrada(incorrecto1) is True
    assert es_cuadrada(correcto) is True
    assert es_cuadrada(incorrecto2) is True
    assert es_cuadrada(incorrecto3) is True
    assert es_cuadrada(incorrecto4) is True
    assert es_cuadrada(incorrecto5) is True
    assert es_cuadrada(incorrecto6) is False

    # casos test son_enteros
    assert son_enteros(incorrecto1) is True
    assert son_enteros(correcto) is True
    assert son_enteros(incorrecto2) is True
    assert son_enteros(incorrecto3) is True
    assert son_enteros(incorrecto4) is False
    assert son_enteros(incorrecto5) is False
    assert son_enteros(incorrecto6) is True

    # casos test fila_correcta
    assert fila_correcta(incorrecto1) is False
    assert fila_correcta(correcto) is True
    assert fila_correcta(incorrecto2) is True
    assert fila_correcta(incorrecto3) is True
    assert fila_correcta(incorrecto4) is True
    assert fila_correcta(incorrecto5) is True
    assert fila_correcta(incorrecto6) is False

    # casos test columna_correcta
    assert columna_correcta(correcto) is True
    assert columna_correcta(incorrecto1) is False
    assert columna_correcta(incorrecto2) is False
    assert columna_correcta(incorrecto3) is True
    assert columna_correcta(incorrecto4) is True
    assert columna_correcta(incorrecto5) is True
    assert columna_correcta(incorrecto6) is False

    # casos test rango_correcto
    assert rango_correcto(correcto) is True
    assert rango_correcto(incorrecto1) is False
    assert rango_correcto(incorrecto2) is True
    assert rango_correcto(incorrecto3) is False
    assert rango_correcto(incorrecto4) is False
    assert rango_correcto(incorrecto5) is False
    assert rango_correcto(incorrecto6) is False
