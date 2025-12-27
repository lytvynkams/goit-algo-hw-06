import networkx as nx
import matplotlib.pyplot as plt

# 1. Створення графа

G = nx.Graph()

# Додаємо вершини (станції)
stations = ["A", "B", "C", "D", "E", "F"]
G.add_nodes_from(stations)

# Додаємо ребра (з’єднання між станціями)
edges = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "D"),
         ("C", "E"), ("D", "E"), ("D", "F"), ("E", "F")]

G.add_edges_from(edges)

# 2. Візуалізація графа

pos = nx.spring_layout(G)       # позиції для красивого вигляду

nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=1000, font_size=12, font_weight='bold')
plt.show()

# 3. Аналіз характеристик

print("Кількість вершин:", G.number_of_nodes())
print("Кількість ребер:", G.number_of_edges())

print("\nСтупінь вершин:")
for node, degree in G.degree():
    print(f"{node}: {degree}")

# Середній ступінь графа
avg_degree = sum(dict(G.degree()).values()) / G.number_of_nodes()
print("\nСередній ступінь вершин:", avg_degree)

# Щільність графа
density = nx.density(G)
print("Щільність графа:", density)

# Центральність вершин
centrality = nx.betweenness_centrality(G)
print("\nЦентральність вершин:")
for node, cent in centrality.items():
    print(f"{node}: {cent:.2f}")