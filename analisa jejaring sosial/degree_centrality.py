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

degree = nx.degree_centrality(G)

print("=== Degree Centrality ===")

for node, value in degree.items():
    print(node, ":", round(value, 2))