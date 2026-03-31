import modul

def main():
    graph = None
    
    while True:
        print("\n" + "="*40)
        print("1. Создать новый граф")
        print("2. Создать случайный граф")
        print("3. Показать граф")
        print("4. Найти города на расстоянии не более T от города A")
        print("5. Выход")
        
        choice = input("Выберите действие (1-5): ").strip()
        
        if choice == '1':
            print("Создание графа вручную...")
            graph = modul.create_graph_manual()
            if graph:
                print("Граф создан успешно!")
        
        elif choice == '2':
            print("Создание случайного графа...")
            graph = modul.create_random_graph()
            if graph:
                print("Случайный граф создан!")
        
        elif choice == '3':
            if graph is not None:
                modul.display_graph(graph)
            else:
                print("Граф не создан! Сначала создайте граф.")
        
        elif choice == '4':
            if graph is not None:
                modul.find_cities_within_distance(graph)
            else:
                print("Граф не создан! Сначала создайте граф.")
        
        elif choice == '5':
            print("Выход из программы...")
            break
        
        else:
            print("Неверный выбор! Введите число от 1 до 5.")


if __name__ == "__main__":
    main()
