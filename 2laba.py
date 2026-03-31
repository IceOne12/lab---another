import random

def generate_sparse_matrix(n, m, sparsity=0.7):
    """Генерирует случайную разреженную матрицу размером n x m."""
    mat = [[0] * m for _ in range(n)]
    fill_prob = 1 - sparsity

    for i in range(n):
        for j in range(m):
            if random.random() < fill_prob:
                mat[i][j] = random.randint(1, 9)

    return mat

def compress_sherman(matrix):
    """Сжимает матрицу по классической схеме Шермана (3 компонента)."""
    AN = []  # Ненулевые элементы
    JA = []  # Номера столбцов
    IA = []  # Указатели на начало строк

    n = len(matrix)
    m = len(matrix[0]) if n > 0 else 0

    IA.append(0)  # IA[0] всегда 0

    for i in range(n):
        for j in range(m):
            value = matrix[i][j]
            if value != 0:
                AN.append(value)
                JA.append(j)
        IA.append(len(AN))  # Позиция начала следующей строки

    return AN, JA, IA

def decompress_sherman(n, m, AN, JA, IA):
    """Восстанавливает матрицу из сжатого формата Шермана."""
    matrix = [[0] * m for _ in range(n)]

    for i in range(n):
        start = IA[i]
        end = IA[i + 1]
        for idx in range(start, end):
            j = JA[idx]
            matrix[i][j] = AN[idx]

    return matrix

def print_sherman_format(AN, JA, IA):
    """Выводит сжатый формат по Шерману."""
    print("AN (ненулевые элементы):", AN)
    print("JA (номера столбцов):", JA)
    print("IA (указатели строк):", IA)

def print_matrix(matrix):
    """Выводит матрицу в обычном формате."""
    for row in matrix:
        print(" ".join(map(str, row)))

def get_input_matrix():
    """Вводит разреженную матрицу от пользователя."""
    n = int(input("Введите количество строк матрицы: "))
    m = int(input("Введите количество столбцов матрицы: "))
    print("Введите элементы матрицы построчно, используя 0 для нулевых элементов:")
    matrix = []
    for i in range(n):
        row = list(map(int, input(f"Строка {i + 1}: ").split()))
        if len(row) != m:
            print(f"Ошибка: ожидалось {m} элементов, получено {len(row)}")
            return get_input_matrix()
        matrix.append(row)
    return matrix, n, m

def get_input_vector(length):
    """Вводит вектор от пользователя."""
    print(f"Введите элементы вектора (размер {length}), используя 0 для нулевых элементов:")
    elements = list(map(int, input().split()))
    if len(elements) != length:
        print(f"Ошибка: ожидалось {length} элементов, получено {len(elements)}")
        return get_input_vector(length)
    return elements

def vector_sherman_multiply(vector, n, m, AN, JA, IA):
    if len(vector) != n:
        raise ValueError(f"Размер вектора ({len(vector)}) должен совпадать с количеством строк матрицы ({n})")

    result = [0] * m  # Результирующий вектор

    # Умножаем вектор на каждую строку матрицы
    for i in range(n):
        start = IA[i]
        end = IA[i + 1]

        # Умножаем элемент вектора на все ненулевые элементы строки матрицы
        for idx in range(start, end):
            j = JA[idx]  # Столбец матрицы
            result[j] += vector[i] * AN[idx]

    return result