import networkx as nx

# 1 Використовуємо граф з Завдання 1

G = nx.Graph()
stations = ["A", "B", "C", "D", "E", "F"]
G.add_nodes_from(stations)
edges = [("A", "B"), ("A", "C"), ("B", "C"), ("B", "D"),
         ("C", "E"), ("D", "E"), ("D", "F"), ("E", "F")]
G.add_edges_from(edges)

# 2 Алгоритми DFS та BFS для знаходження шляхів

start_node = "A"
end_node = "F"

# DFS
dfs_path = list(nx.dfs_edges(G, source=start_node))
dfs_nodes_path = [start_node] + [v for u, v in dfs_path if v not in dfs_path]  # шлях в порядку обходу
dfs_nodes_path = list(nx.dfs_preorder_nodes(G, source=start_node))
print("DFS шлях (попередній обхід):", list(dfs_nodes_path))

# BFS
bfs_nodes_path = list(nx.shortest_path(G, source=start_node, target=end_node, method='breadth_first'))
print("BFS шлях (найкоротший):", bfs_nodes_path)

# 3 Пояснення різниці

print("\nТрохи пояснення:")
print("DFS обходить граф глибоко, тому шлях може бути довший і залежить від порядку обробки сусідів.")
print("BFS завжди знаходить найкоротший шлях від початкової вершини до цільової вершини.")