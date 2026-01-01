import networkx as nx
import matplotlib.pyplot as plt
import random
import time

# Set seed for reproducibility
random.seed(42)

# Create a random connected graph with 7 nodes
num_nodes = 10
G = nx.generators.random_graphs.erdos_renyi_graph(n=num_nodes, p=0.5)
while not nx.is_connected(G):
    G = nx.generators.random_graphs.erdos_renyi_graph(n=num_nodes, p=0.5)

# Assign random weights between 1 and 20 to edges
for u, v in G.edges():
    G[u][v]['weight'] = random.randint(1, 20)

pos = nx.spring_layout(G, seed=42)

def draw_step(graph, mst_edges, pos, title):
    plt.clf()
    nx.draw(graph, pos, with_labels=True, node_color='lightblue', node_size=700)
    edge_labels = nx.get_edge_attributes(graph, 'weight')
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels)
    # Draw MST edges in red, thicker
    nx.draw_networkx_edges(graph, pos, edgelist=mst_edges, edge_color='red', width=3)
    plt.title(title)
    plt.pause(1)  # Pause for 1 second so you can see the step

def prim_step_by_step(graph, start=0):
    visited = set([start])
    edges = []
    mst_edges = []
    # Use a min-heap to store edges crossing the cut
    import heapq
    for v in graph.neighbors(start):
        heapq.heappush(edges, (graph[start][v]['weight'], start, v))

    plt.figure(figsize=(8, 6))
    draw_step(graph, mst_edges, pos, f"Starting Prim's from node {start}")

    while edges:
        weight, u, v = heapq.heappop(edges)
        if v not in visited:
            visited.add(v)
            mst_edges.append((u, v))
            draw_step(graph, mst_edges, pos, f"Add edge ({u}, {v}) with weight {weight}")
            for w in graph.neighbors(v):
                if w not in visited:
                    heapq.heappush(edges, (graph[v][w]['weight'], v, w))
    plt.show()

def kruskal_step_by_step(graph):
    mst_edges = []
    uf = nx.utils.UnionFind()
    edges = list(graph.edges(data=True))
    edges.sort(key=lambda x: x[2]['weight'])

    plt.figure(figsize=(8, 6))
    draw_step(graph, mst_edges, pos, "Starting Kruskal's algorithm")

    for u, v, d in edges:
        if uf[u] != uf[v]:
            uf.union(u, v)
            mst_edges.append((u, v))
            draw_step(graph, mst_edges, pos, f"Add edge ({u}, {v}) with weight {d['weight']}")
    plt.show()

# Run the step-by-step animations
print("Prim's algorithm step-by-step:")
prim_step_by_step(G, start=0)

print("Kruskal's algorithm step-by-step:")
kruskal_step_by_step(G)

