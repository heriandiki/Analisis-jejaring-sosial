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

density = nx.density(G)
diameter = nx.diameter(G)
avg_path = nx.average_shortest_path_length(G)

print("=== Analisis Global Jejaring ===")

print("Density :", round(density, 2))
print("Diameter :", diameter)
print("Average Path Length :", round(avg_path, 2))