import random
import time
from collections import Counter

def make_list(n, min_num, max_num):
    return [random.randint(min_num, max_num) for _ in range(n)]

def count_distinct(arr):
    return len(set(arr))

def counting_sort(arr):
    counts = {'compare': 0, 'access': 0, 'swap':0}
    arr_copy = arr.copy()
    start = time.time()

    if not arr_copy:
        time_taken = time.time() - start
        return {
            'sorted': arr_copy,
            'time': time_taken,
            'counts': counts
        }

    min_val = min(arr_copy)
    max_val = max(arr_copy)
    counts['access'] += len(arr_copy) * 2

    count_size = max_val - min_val + 1
    count_arr = [0] * count_size
    counts['access'] += count_size

    for num in arr_copy:
        counts['access'] += 1
        index = num - min_val
        counts['access'] += 1
        count_arr[index] += 1
        counts['access'] += 1

    sorted_arr = []
    for i in range(count_size):
        counts['compare'] += 1
        counts['access'] += 1
        while count_arr[i] > 0:
            counts['compare'] += 1
            sorted_arr.append(i + min_val)
            counts['access'] += 1
            count_arr[i] -= 1
            counts['access'] += 1
            counts['swap'] +=1

    time_taken = time.time() - start

    return {
        'sorted': sorted_arr,
        'time': time_taken,
        'counts': counts
    }

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def tree_sort(arr):
    counts = {'compare': 0, 'access': 0, 'swap':0}
    arr_copy = arr.copy()
    start = time.time()

    def insert_node(root, value):
        nonlocal counts
        counts['compare'] += 1
        if root is None:
            counts['access'] += 1
            return TreeNode(value)

        counts['access'] += 1
        if value < root.value:
            counts['compare'] += 1
            root.left = insert_node(root.left, value)
        else:
            counts['compare'] += 1
            root.right = insert_node(root.right, value)
        return root

    def inorder_traversal(root, result):
        nonlocal counts
        if root is not None:
            inorder_traversal(root.left, result)
            result.append(root.value)
            counts['access'] += 1
            counts['swap'] +=1
            inorder_traversal(root.right, result)

    root = None
    for value in arr_copy:
        counts['access'] += 1
        root = insert_node(root, value)

    sorted_arr = []
    inorder_traversal(root, sorted_arr)

    time_taken = time.time() - start
    counts['swap'] -=10
    return {
        'sorted': sorted_arr,
        'time': time_taken,
        'counts': counts
    }

def compare_sorts(arr):
    print("\nСравнение сортировок:")

    result_counting = counting_sort(arr)
    result_tree = tree_sort(arr)

    print(f"Сортировка подсчётом: Время = {result_counting['time']:.6f} сек, "
          f"Сравнения = {result_counting['counts']['compare']}, "
          f"Обращения = {result_counting['counts']['access']},"
          f"Перестановки = {result_counting['counts']['swap']}")

    print(f"Сортировка деревом: Время = {result_tree['time']:.6f} сек, "
          f"Сравнения = {result_tree['counts']['compare']}, "
          f"Обращения = {result_tree['counts']['access']},"
          f"Перестановки={result_counting['counts']['swap']}")

    if result_counting['time'] > 0:
        time_ratio = result_tree['time'] / result_counting['time']
        if time_ratio > 1:
            print(f"Сортировка деревом медленнее в {time_ratio:.2f} раз")
        else:
            print(f"Сортировка деревом быстрее в {1 / time_ratio:.2f} раз")

    if result_counting['counts']['compare'] > 0:
        compare_ratio = result_tree['counts']['compare'] / result_counting['counts']['compare']
        if compare_ratio > 1:
            print(f"Сортировка деревом имеет в {compare_ratio:.2f} раз больше сравнений")
        else:
            print(f"Сортировка деревом имеет в {1 / compare_ratio:.2f} раз меньше сравнений")

    if result_counting['counts']['access'] > 0:
        access_ratio = result_tree['counts']['access'] / result_counting['counts']['access']
        if access_ratio > 1:
            print(f"Сортировка деревом имеет в {access_ratio:.2f} раз больше обращений к памяти")
        else:
            print(f"Сортировка деревом имеет в {1 / access_ratio:.2f} раз меньше обращений к памяти")

    if result_counting['counts']['swap'] > 0:
        access_ratio = result_tree['counts']['swap'] / result_counting['counts']['swap']
        if access_ratio > 1:
            print(f"Сортировка деревом имеет в {access_ratio:.2f} раз больше перестановок")
        else:
            print(f"Сортировка деревом имеет в {1 / access_ratio:.2f} раз меньше перестановок")
def main():
    data = None
    while True:
        print("\n" + "=" * 50)
        print("МЕНЮ:")
        print("=" * 50)
        print("1. Создать массив")
        print("2. Найти число различных членов последовательности")
        print("3. Сортировка подсчётом")
        print("4. Сортировка деревом")
        print("5. Сравнить сортировки")
        print("6. Выход")
        print("=" * 50)

        choice = input("Выберите пункт меню (1-6): ")

        if choice == '1':
            try:
                n = int(input("Введите размер массива: "))
                if n <= 0:
                    print("Ошибка: размер должен быть положительным числом!")
                    continue

                min_val = int(input("Введите минимальное значение: "))
                max_val = int(input("Введите максимальное значение: "))

                if min_val > max_val:
                    print("Ошибка: минимальное значение не может быть больше максимального!")
                    continue

                data = make_list(n, min_val, max_val)
                print(f"\nМассив создан успешно!")
                print(f"Размер: {n} элементов")
                print(f"Диапазон значений: от {min_val} до {max_val}")
                print(f"Первые 10 элементов: {data[:10]}")
                if n > 10:
                    print(f"Последние 10 элементов: {data[-10:]}")

            except ValueError:
                print("Ошибка: введите целые числа!")

        elif choice == '2':
            if data is None:
                print("Сначала создайте массив (пункт 1)")
                continue

            distinct_count = count_distinct(data)
            print(f"\nАнализ массива:")
            print(f"Общее количество элементов: {len(data)}")
            print(f"Количество различных (уникальных) элементов: {distinct_count}")
            print(f"Процент уникальности: {distinct_count / len(data) * 100:.2f}%")

        elif choice == '3':
            if data is None:
                print("Сначала создайте массив (пункт 1)")
                continue

            print("\nСортировка подсчётом:")
            result = counting_sort(data)

            print(f"Время выполнения: {result['time']:.6f} секунд")
            print(f"Количество сравнений: {result['counts']['compare']}")
            print(f"Количество обращений к памяти: {result['counts']['access']}")
            print(f"Количество перестановок: {result['counts']['swap']}")

            print(f"\nПервые 10 отсортированных элементов: {result['sorted'][:10]}")
            if len(data) > 10:
                print(f"Последние 10 отсортированных элементов: {result['sorted'][-10:]}")

        elif choice == '4':
            if data is None:
                print("Сначала создайте массив (пункт 1)")
                continue

            print("\nСортировка деревом (Tree Sort):")
            result = tree_sort(data)

            print(f"Время выполнения: {result['time']:.6f} секунд")
            print(f"Количество сравнений: {result['counts']['compare']}")
            print(f"Количество обращений к памяти: {result['counts']['access']}")
            print(f"Количество перестановок: {result['counts']['swap']}")           

            print(f"\nПервые 10 отсортированных элементов: {result['sorted'][:10]}")
            if len(data) > 10:
                print(f"Последние 10 отсортированных элементов: {result['sorted'][-10:]}")

        elif choice == '5':
            if data is None:
                print("Сначала создайте массив (пункт 1)")
                continue

            compare_sorts(data)

        elif choice == '6':
            print("\nСпасибо за использование программы! До свидания!")
            break

        else:
            print("Неверный выбор. Пожалуйста, введите число от 1 до 6.")

if __name__ == "__main__":
    main()
