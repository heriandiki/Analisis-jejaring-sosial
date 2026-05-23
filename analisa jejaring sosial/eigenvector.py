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

eigen = nx.eigenvector_centrality(G)

print("=== Eigenvector Centrality ===")

for node, value in eigen.items():
    print(node, ":", round(value, 2))