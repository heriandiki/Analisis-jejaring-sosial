import networkx as nx

G = nx.Graph()

G.add_edges_from([
    ("A", "B"),
    ("A", "C"),
    ("B", "C"),
    ("B", "D"),
    ("C", "D"),
    ("C", "E"),
    ("D", "E")
])

closeness = nx.closeness_centrality(G)

print("=== Closeness Centrality ===")

for node, value in closeness.items():
    print(node, ":", round(value, 2))