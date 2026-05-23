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

betweenness = nx.betweenness_centrality(G)

print("=== Betweenness Centrality ===")

for node, value in betweenness.items():
    print(node, ":", round(value, 2))