from laba_2 import *

def main():
    print("Программа для работы с разреженными матрицами в разреженном строчном формате.")
    
    # Выбор режима работы
    print("Выберите операцию:")
    print("1 - Умножение вектора на матрицу")
    operation = input("Ваш выбор: ")
    
    if operation == "1":
        # Режим умножения вектора на матрицу
        choice = input(
            "Выберите режим ввода матрицы:\n1 - Ввести матрицу вручную\n2 - Сгенерировать случайную матрицу\nВаш выбор: ")
        
        if choice == "1":
            matrix, n, m = get_input_matrix()
        else:
            n = int(input("Введите количество строк матрицы: "))
            m = int(input("Введите количество столбцов матрицы: "))
            sparsity = float(input("Введите коэффициент разреженности (0-1, где 1 - полностью нулевая): ") or "0.7")
            matrix = generate_sparse_matrix(n, m, sparsity)
            print("\nСгенерированная матрица:")
            print_matrix(matrix)
        
        print("\nМатрица в разреженном строчном формате:")
        AN, JA, IA = compress_sherman(matrix)
        print_sherman_format(AN, JA, IA)
        
        # Ввод вектора
        print(f"\nВвод вектора-строки (размер {n}):")
        vector = get_input_vector(n)
        print("Введенный вектор:", vector)
        
        # Умножение
        print("\nРезультат умножения вектора на матрицу:")
        result_vector = vector_sherman_multiply(vector, n, m, AN, JA, IA)
        print("Результирующий вектор:", result_vector)
        
        # Проверка обычным умножением
        print("\n=== Проверка ===")
        check_result = [0] * m
        for j in range(m):
            for i in range(n):
                check_result[j] += vector[i] * matrix[i][j]
        print("Результат обычного умножения:", check_result)
        print("Результаты совпадают:", result_vector == check_result)
        


# Демонстрация работы с примером
def demonstrate():
    print("\n" + "=" * 50)
    print("Демонстрация работы формата Шермана")
    
    # Пример матрицы 3x4
    matrix = [
        [1, 0, 0, 4],
        [0, 0, 3, 0],
        [2, 0, 0, 5]
    ]
    
    print("Исходная матрица:")
    print_matrix(matrix)
    
    AN, JA, IA = compress_sherman(matrix)
    print("\nВ формате Шермана:")
    print_sherman_format(AN, JA, IA)
    
    # Восстановление
    restored = decompress_sherman(3, 4, AN, JA, IA)
    print("\nВосстановленная матрица:")
    print_matrix(restored)
    
    # Умножение на вектор
    vector = [1, 2, 3]
    print(f"\nУмножение на вектор: {vector}")
    result = vector_sherman_multiply(vector, 3, 4, AN, JA, IA)
    print("Результат:", result)

if __name__ == "__main__":
    demonstrate()  
    main()
