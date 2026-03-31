def to_boolean_matrix(matrix):
    
    n = len(matrix)
    return [[1 if matrix[i][j] != 0 else 0 for j in range(n)] for i in range(n)]

def multiply_matrices_boolean(A, B):
    
    n = len(A)
    result = [[0] * n for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            current_sum = 0
            for k in range(n):
                current_sum += A[i][k] * B[k][j]
            
            result[i][j] = 1 if current_sum > 0 else 0
    
    return result

def logical_sum_matrices(A, B):
    
    n = len(A)
    result = [[0] * n for _ in range(n)]
    
    for i in range(n):
        for j in range(n):
            
            result[i][j] = int(A[i][j] or B[i][j])
    
    return result

def matrices_equal(A, B):
    
    n = len(A)
    for i in range(n):
        for j in range(n):
            if A[i][j] != B[i][j]:
                return False
    return True

def print_matrix(matrix, name=""):
    
    if name:
        print(f"\n{name}:")
    for row in matrix:
        print(" ".join(map(str, row)))
    print() 


print("Введите размер квадратной матрицы n:")
while True:
    try:
        n = int(input("n = "))
        if n <= 0:
            print("Размер матрицы должен быть положительным числом.")
            continue
        break
    except ValueError:
        print("Некорректный ввод. Пожалуйста, введите целое число.")

print(f"\nВведите матрицу {n}×{n} (по строкам, элементы через пробел, 0 или 1):")

input_matrix_raw = []
for i in range(n):
    while True:
        try:
            row_input = input(f"Строка {i+1}: ").split()
            
            row = [int(x) for x in row_input]

            
            if len(row) < n:
                row += [0] * (n - len(row))
            
            input_matrix_raw.append(row[:n])
            break 
        except ValueError:
            print("Некорректный ввод. Пожалуйста, введите числа через пробел.")
        except IndexError:
            print("Ошибка при обработке строки. Убедитесь, что строка не пуста.")


A = to_boolean_matrix(input_matrix_raw)

print("\n" + "=" * 50)
print("Начинаем поиск транзитивного замыкания:")
print("=" * 50)

print_matrix(A, "Исходная булева матрица A (ρ)")


current_A = [row[:] for row in A] 
iteration = 1

while True:
    print(f"\n{'='*30}")
    print(f"Итерация {iteration}:")
    print(f"{'='*30}")
    
   

    print("1. Вычисляем матрицу композиции ρ² = ρ ⋅ ρ:")
    
    composition = multiply_matrices_boolean(current_A, current_A)
    print_matrix(composition, "Матрица композиции ρ²")

    print("\n2. Находим логическую сумму Ap = current_A ∨ composition:")
    
    Ap = logical_sum_matrices(current_A, composition)
    print_matrix(Ap, "Промежуточная матрица Ap")

    print(f"\n3. Сравниваем текущую матрицу и Ap:")
    print_matrix(current_A, "Текущая матрица")
    print_matrix(Ap, "Матрица Ap")
    
    if matrices_equal(current_A, Ap):
        print(f"\n✓ Матрицы РАВНЫ!")
        print(f"✓ Транзитивное замыкание найдено за {iteration} итераций!")
        print(f"✓ Ap - искомая транзитивная матрица")
        break
    else:
        print(f"\n✗ Матрицы НЕ РАВНЫ (current_A ≠ Ap)")
        print("Продолжаем операции умножения и сложения")
        
        
        current_A = Ap
        iteration += 1

print("\n" + "=" * 50)
print("РЕЗУЛЬТАТ:")
print("=" * 50)
print_matrix(Ap, "Транзитивное замыкание матрицы")

