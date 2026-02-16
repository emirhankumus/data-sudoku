# pylint: disable=missing-docstring

def sudoku_validator(grid):
    # 1'den 9'a kadar olan sayıların referans kümesi
    reference = set(range(1, 10))

    # 1. SATIR KONTROLÜ
    for row in grid:
        if set(row) != reference:
            return False

    # 2. SÜTUN KONTROLÜ
    for col_idx in range(9):
        column = [grid[row_idx][col_idx] for row_idx in range(9)]
        if set(column) != reference:
            return False

    # 3. 3x3 KARE KONTROLÜ
    for i in range(0, 9, 3):
        for j in range(0, 9, 3):
            square = []
            for row_offset in range(3):
                for col_offset in range(3):
                    square.append(grid[i + row_offset][j + col_offset])
            if set(square) != reference:
                return False

    return True
