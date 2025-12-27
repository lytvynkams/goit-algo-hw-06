import networkx as nx

# 1 Створюємо граф з вагами ребер

G = nx.Graph()

# Вершини
stations = ["A", "B", "C", "D", "E", "F"]
G.add_nodes_from(stations)

# Ребра з вагами (наприклад, відстань між станціями)
edges = [
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 1),
    ("B", "D", 5),
    ("C", "E", 8),
    ("D", "E", 2),
    ("D", "F", 6),
    ("E", "F", 3)
]

# Додаємо ребра з вагами
for u, v, w in edges:
    G.add_edge(u, v, weight=w)

# 2 Алгоритм Дейкстри

# Приклад: знайдемо найкоротший шлях від "A" до "F"
shortest_path = nx.dijkstra_path(G, source="A", target="F", weight="weight")
shortest_distance = nx.dijkstra_path_length(G, source="A", target="F", weight="weight")

print("Найкоротший шлях від A до F:", shortest_path)
print("Вага цього шляху:", shortest_distance)

# 3 Найкоротші шляхи між усіма вершинами

all_pairs_shortest_paths = dict(nx.all_pairs_dijkstra_path(G, weight="weight"))

print("\nНайкоротші шляхи між усіма вершинами:")
for start, paths in all_pairs_shortest_paths.items():
    print(f"\nВід {start}:")
    for end, path in paths.items():
        if start != end:
            distance = nx.dijkstra_path_length(G, source=start, target=end, weight="weight")
            print(f"  До {end}: шлях {path}, вага = {distance}")