import math
import time
from tsp_data import tsp_instances

def calculate_distance(city1, city2):
    #obliczanie odleglosci euklidesowej między dwoma punktami (wzór z pitagorasa)
    return math.sqrt((city1[0] - city2[0])**2 + (city1[1] - city2[1])**2)

def nearest_neighbot_tsp(cities):
    #algorytm zachłanny dla TSP (zawsze idzie do najbliższego nieodwiedzonego miasta
    if not cities:
        return [], 0.0

    num_cities = len(cities)

    #zbiór nieodwiedzonych miast
    unvisited = set(range(1, num_cities))

    current_city = 0
    path = [current_city]
    total_distance = 0.0

    #dpoóki są miasta do odwiedzenia
    while unvisited:
        nearest_city = None
        min_dist = float('inf') #początkowa minimalna odległośc na nieskonczonosc

        #szukamy najbliższego miasta z puli nieodwiedzonych
        for candidate_city in unvisited:
            dist = calculate_distance(cities[current_city], cities[candidate_city])
            if dist < min_dist:
                min_dist = dist
                nearest_city = candidate_city

        #przechodzimy do znalezionego miasta
        path.append(nearest_city)
        total_distance += min_dist
        unvisited.remove(nearest_city)
        current_city = nearest_city

    #wracamy do punktu startowego
    start_city = path[0]
    return_dist = calculate_distance(cities[current_city], cities[start_city])
    total_distance += return_dist
    path.append(start_city)

    return path, total_distance

def run_and_save(instance_name, cities):

    start_time = time.perf_counter()
    path, distance = nearest_neighbot_tsp(cities)

    end_time = time.perf_counter()
    execution_time = end_time - start_time

    with open("wyniki.txt", "a", encoding="utf-8") as file:
        file.write(f"Zbiór danych: {instance_name}\n")
        file.write(f"Liczba miast: {len(cities)}\n")
        file.write(f"Czas działania: {execution_time: .6f} sekund\n")
        file.write(f"Całkowita dlugość trasy: {distance: .2f}\n")
        file.write(f"Trasa (indeksy miast): {'->'.join(map(str, path))}\n")
        file.write("-" * 50 +"\n")

    print(f"Zakończono analizę zbioru {instance_name}. Wyniki zapisano do pliku wyniki.txt")



if __name__ == "__main__":
    with open("wyniki.txt", "w", encoding="utf-8") as f:
        f.write("=== RAPORT Z WYKONANIA ALGORYTMU ZACHŁANNEGO (TSP) ===\n\n")

        #Uruchamiamy algorytm dla każdego zestawu danych z naszego pliku tsp_data.py
        for name, data in tsp_instances.items():
            run_and_save(name, data)