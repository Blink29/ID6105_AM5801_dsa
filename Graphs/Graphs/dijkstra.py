import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random
import heapq

def generate_random_graph(num_vertices, num_edges, max_weight=10):
    G = nx.Graph()
    G.add_nodes_from(range(num_vertices))
    edges_added = 0
    while edges_added < num_edges:
        u = random.randint(0, num_vertices - 1)
        v = random.randint(0, num_vertices - 1)
        if u != v and not G.has_edge(u, v):
            weight = random.randint(1, max_weight)
            G.add_edge(u, v, weight=weight)
            edges_added += 1
    return G

def dijkstra_steps(graph, start):
    dist = {v: float('inf') for v in graph.nodes}
    dist[start] = 0
    parent = {v: None for v in graph.nodes}
    pq = [(0, start)]
    visited = set()

    # Yield initial state
    yield dist.copy(), parent.copy(), visited.copy()

    while pq:
        current_dist, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        # Yield after node visited
        yield dist.copy(), parent.copy(), visited.copy()
        for v in graph.neighbors(u):
            weight = graph[u][v]['weight']
            if dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                parent[v] = u
                heapq.heappush(pq, (dist[v], v))
                # Yield after relaxing edge
                yield dist.copy(), parent.copy(), visited.copy()

def build_tree_from_parent(parent, start):
    tree = nx.DiGraph()
    tree.add_node(start)
    for child, par in parent.items():
        if par is not None:
            tree.add_edge(par, child)
    return tree

def draw_graph(ax, graph, pos, dist, visited, parent, start):
    ax.clear()
    ax.set_title("Graph with shortest paths")
    # Draw all nodes
    nx.draw_networkx_nodes(graph, pos, ax=ax, node_color='lightgray')
    # Color visited nodes
    nx.draw_networkx_nodes(graph, pos, nodelist=visited, ax=ax, node_color='orange')
    # Highlight start node
    nx.draw_networkx_nodes(graph, pos, nodelist=[start], ax=ax, node_color='green')

    # Draw edges
    nx.draw_networkx_edges(graph, pos, ax=ax, edge_color='lightgray')

    # Highlight edges in the current shortest path tree
    tree_edges = [(par, child) for child, par in parent.items() if par is not None]
    nx.draw_networkx_edges(graph, pos, edgelist=tree_edges, ax=ax, edge_color='blue', width=2)

    # Draw labels on nodes (distance)
    labels = {node: (f"{dist[node]:.1f}" if dist[node] != float('inf') else "∞") for node in graph.nodes}
    nx.draw_networkx_labels(graph, pos, labels=labels, ax=ax)

    # Draw edge labels (weights)
    edge_labels = nx.get_edge_attributes(graph, 'weight')
    nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels, ax=ax)

    ax.axis('off')

def draw_tree(ax, tree, pos):
    ax.clear()
    ax.set_title("Shortest Path Tree")
    if len(tree.nodes) == 0:
        return
    nx.draw(tree, pos, ax=ax, node_color='lightblue', with_labels=True, arrows=True)
    ax.axis('off')

def create_animation(graph, start):
    pos = nx.spring_layout(graph, seed=42)  # Fixed layout for consistency
    steps = list(dijkstra_steps(graph, start))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

    def update(frame):
        dist, parent, visited = steps[frame]
        draw_graph(ax1, graph, pos, dist, visited, parent, start)
        tree = build_tree_from_parent(parent, start)
        draw_tree(ax2, tree, pos)
        fig.suptitle(f"Step {frame+1} / {len(steps)}")
        return ax1, ax2

    ani = animation.FuncAnimation(fig, update, frames=len(steps), interval=700, repeat=False)
    plt.show()

if __name__ == "__main__":
    num_vertices = 10
    num_edges = 20
    G = generate_random_graph(num_vertices, num_edges)
    start_vertex = 0
    create_animation(G, start_vertex)

