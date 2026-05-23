import networkx as nx
import matplotlib.pyplot as plt

# Membuat graf
G = nx.Graph()

# Menambahkan node
G.add_nodes_from(["A", "B", "C", "D", "E"])

# Menambahkan edge
G.add_edges_from([
    ("A", "B"),
    ("A", "C"),
    ("B", "C"),
    ("B", "D"),
    ("C", "D"),
    ("C", "E"),
    ("D", "E")
])

# Menggambar graf
plt.figure(figsize=(6,6))

nx.draw(
    G,
    with_labels=True,
    node_color='lightblue',
    node_size=2000,
    font_size=12,
    font_weight='bold'
)

plt.title("Graf Jejaring Komunikasi Organisasi")

plt.show()