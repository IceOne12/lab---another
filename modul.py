import random
from collections import deque
import heapq


def create_graph_manual():
    """Создание взвешенного графа вручную"""
    graph = {}
    
    print("\nСоздание взвешенного графа")
    
    try:
        num_vertices = int(input("Введите количество вершин: "))
        if num_vertices <= 0:
            print("Количество вершин должно быть положительным!")
            return None
        
        for i in range(num_vertices):
            graph[i] = {}  # Теперь храним словарь: сосед -> расстояние
        
        print("\nДобавление рёбер (формат: вершина1 вершина2 расстояние)")
        print("Если расстояние не указано, будет сгенерировано случайно (1-15)")
        print("Для завершения ввода введите 'stop'")
        
        while True:
            edge_input = input("Введите ребро: ").strip()
            if edge_input.lower() == 'stop':
                break
            
            try:
                parts = edge_input.split()
                if len(parts) == 2:
                    v1, v2 = map(int, parts)
                    distance = random.randint(1, 15)
                elif len(parts) == 3:
                    v1, v2, distance = map(int, parts)
                else:
                    print("Ошибка: введите 2 или 3 числа через пробел!")
                    continue
                
                if v1 < 0 or v1 >= num_vertices or v2 < 0 or v2 >= num_vertices:
                    print(f"Ошибка: вершины должны быть в диапазоне 0 до {num_vertices - 1}")
                    continue
                
                if distance <= 0:
                    print("Ошибка: расстояние должно быть положительным!")
                    continue
                
                # Добавляем ребро в обе стороны с весом
                graph[v1][v2] = distance
                graph[v2][v1] = distance
                
                print(f"Ребро ({v1}, {v2}) добавлено с расстоянием {distance}")
            
            except ValueError:
                print("Ошибка: введите целые числа!")
        
        print("Взвешенный граф создан успешно!")
        return graph
    
    except ValueError:
        print("Ошибка: введите целое число!")
        return None


def create_random_graph():
    """Создание случайного взвешенного графа"""
    try:
        num_vertices = int(input("Введите количество вершин: "))
        if num_vertices <= 0:
            print("Количество вершин должно быть положительным!")
            return None
        
        max_possible_edges = num_vertices * (num_vertices - 1) // 2
        print(f"Максимально возможное количество рёбер: {max_possible_edges}")
        
        num_edges = int(input("Введите количество рёбер: "))
        
        if num_edges < 0:
            print("Количество рёбер не может быть отрицательным!")
            return None
        
        if num_edges > max_possible_edges:
            print(f"Ошибка: невозможно создать {num_edges} рёбер!")
            return None
        
        # Инициализируем граф как словарь словарей
        graph = {i: {} for i in range(num_vertices)}
        
        edges_added = 0
        attempts = 0
        max_attempts = num_edges * 10
        
        while edges_added < num_edges and attempts < max_attempts:
            v1 = random.randint(0, num_vertices - 1)
            v2 = random.randint(0, num_vertices - 1)
            
            if v1 != v2 and v2 not in graph[v1]:
                distance = random.randint(1, 15)  # Случайное расстояние от 1 до 15
                graph[v1][v2] = distance
                graph[v2][v1] = distance
                edges_added += 1
                print(f"Добавлено ребро ({v1}, {v2}) с расстоянием {distance}")
            
            attempts += 1
        
        print(f"Создан взвешенный граф с {num_vertices} вершинами и {edges_added} рёбрами")
        return graph
    
    except ValueError:
        print("Ошибка: введите целое число!")
        return None


def display_graph(graph):
    """Отображение взвешенного графа"""
    if not graph:
        print("Граф пуст!")
        return
    
    print("\nТекущий взвешенный граф:")
    print("Список смежности (вершина: {сосед: расстояние}):")
    for vertex in sorted(graph.keys()):
        neighbors = graph[vertex]
        if neighbors:
            neighbors_str = ", ".join([f"{neighbor}({dist})" for neighbor, dist in sorted(neighbors.items())])
            print(f"Вершина {vertex}: {neighbors_str}")
        else:
            print(f"Вершина {vertex}: нет соседей")


def find_cities_within_distance(graph):
    """Поиск городов на расстоянии не более T от города A (с учетом весов)"""
    if not graph:
        print("Граф пуст!")
        return
    
    print("\n=== Поиск городов на расстоянии не более T от города A ===")
    
    try:
        city_A = int(input("Введите город A (номер вершины): "))
        T = int(input("Введите максимальное расстояние T: "))
        
        if city_A not in graph:
            print(f"Ошибка: город {city_A} не существует в графе!")
            return
        
        if T < 0:
            print("Ошибка: расстояние T не может быть отрицательным!")
            return
        
    
        distances = {city: float('inf') for city in graph}
        distances[city_A] = 0
        visited = set()
        
        
        heap = [(0, city_A)]
        
        print(f"\nНачинаем поиск из города {city_A} с максимальным расстоянием {T}")
        
        while heap:
            current_distance, current_city = heapq.heappop(heap)
            
            if current_city in visited:
                continue
            
            visited.add(current_city)
            print(f"Обрабатываем город {current_city} (текущее расстояние: {current_distance})")
            
            for neighbor, weight in graph[current_city].items():
                distance = current_distance + weight
                
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(heap, (distance, neighbor))
                    print(f"  Обновлен путь до города {neighbor}: новое расстояние {distance}")
        
        
        cities_within_distance = []
        for city, distance in distances.items():
            if distance <= T:
                cities_within_distance.append((city, distance))
        
       
        cities_within_distance.sort(key=lambda x: x[1])
        
        
        print(f"\n=== РЕЗУЛЬТАТЫ ===")
        print(f"Города на расстоянии не более {T} от города {city_A}:")
        
        if not cities_within_distance:
            print("Нет таких городов")
        else:
            print("\nГород | Расстояние")
            print("------|-----------")
            for city, distance in cities_within_distance:
                if city == city_A:
                    print(f"  {city}   |    0 (начальный город)")
                else:
                    print(f"  {city}   |    {distance}")
        
        print(f"\nСтатистика:")
        print(f"Всего найдено городов: {len(cities_within_distance)}")
        print(f"Максимальное допустимое расстояние: {T}")
        
      
        print(f"\nВсе расстояния от города {city_A}:")
        for city in sorted(distances.keys()):
            dist = distances[city]
            if dist == float('inf'):
                print(f"  Город {city}: недостижим")
            else:
                print(f"  Город {city}: {dist}")
        
        return cities_within_distance
    
    except ValueError:
        print("Ошибка: введите целые числа для города A и расстояния T!")
        return None


