import networkx as nx
import matplotlib.pyplot as plt
import random


def MyMinimumSpannigTree(G):
    """
    Calculates the Minimum Spanning Tree using Prim's Algorithm.
    """
    print(f"\nRunning MST Algorithm (Prim's)...")

    mst = nx.Graph()
    mst.add_nodes_from(G.nodes(data=True))
    start_node = list(G.nodes())[0]
    visited = {start_node}

    # Edges in the actual MST
    mst_edges = []

    # Total nodes needed
    num_nodes = G.number_of_nodes()

    print(f"Starting at node: {start_node}")

    while len(visited) < num_nodes:
        min_edge = None
        min_weight = float('inf')

        for u in visited:
            for v, data in G[u].items():  # Neighbors of u
                if v not in visited:
                    weight = data.get('weight', 1)
                    if weight < min_weight:
                        min_weight = weight
                        min_edge = (u, v)

        if min_edge:
            u, v = min_edge
            mst_edges.append((u, v, min_weight))
            visited.add(v)
            mst.add_edge(u, v, weight=min_weight)
            print(f"Added edge ({u}, {v}) with weight {min_weight}. Visited nodes: {list(visited)}")
        else:
            # if Graph is not be connected
            print("Graph is not connected? Cannot complete MST.")
            break

    return mst


def draw_and_save(G, title, filename):
    plt.figure(figsize=(8, 6))
    pos = nx.spring_layout(G, seed=42)  # Consistent layout
    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=700, font_size=10, font_weight='bold')

    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title(title)
    plt.savefig(filename)
    plt.close()
    print(f"Saved plot to {filename}")


def run_task_2():
    # CASE 1
    print("\n--- TEST CASE 1 (6 Nodes, 10 Edges) ---")
    G1 = nx.Graph()
    G1.add_nodes_from(range(1, 7))
    edges1 = [
        (1, 2, 4), (1, 3, 2),
        (2, 3, 5), (2, 4, 10),
        (3, 4, 3), (3, 5, 8),
        (4, 5, 4), (4, 6, 11),
        (5, 6, 5), (1, 6, 15)
    ]
    # Ensure graph is connected and has 6 nodes, 10 edges (We have 10 edges here)
    G1.add_weighted_edges_from(edges1)

    draw_and_save(G1, "Original Graph 1", "graph1_original.png")
    mst1 = MyMinimumSpannigTree(G1)
    draw_and_save(mst1, "MST 1 (Prim's)", "graph1_mst.png")

    # CASE 2
    print("\n--- TEST CASE 2 (5 Nodes, 8 Edges) ---")
    G2 = nx.Graph()
    G2.add_nodes_from(['A', 'B', 'C', 'D', 'E'])
    edges2 = [
        ('A', 'B', 1), ('B', 'C', 4), ('C', 'D', 3), ('D', 'E', 2),
        ('A', 'C', 7), ('B', 'D', 5), ('C', 'E', 6), ('A', 'E', 12)
    ]
    G2.add_weighted_edges_from(edges2)

    draw_and_save(G2, "Original Graph 2", "graph2_original.png")
    mst2 = MyMinimumSpannigTree(G2)
    draw_and_save(mst2, "MST 2 (Prim's)", "graph2_mst.png")

    # CASE 3
    print("\n--- TEST CASE 3 (7 Nodes, 9 Edges) ---")
    G3 = nx.Graph()
    G3.add_nodes_from(range(1, 8))
    edges3 = [
        (1, 2, 10), (1, 3, 20),
        (2, 4, 5), (2, 5, 6),
        (3, 6, 4), (3, 7, 8),
        (4, 5, 2), (6, 7, 1),
        (2, 3, 30)
    ]
    G3.add_weighted_edges_from(edges3)

    draw_and_save(G3, "Original Graph 3", "graph3_original.png")
    mst3 = MyMinimumSpannigTree(G3)
    draw_and_save(mst3, "MST 3 (Prim's)", "graph3_mst.png")


if __name__ == "__main__":
    try:
        run_task_2()
    except ImportError:
        print("Please install networkx and matplotlib to run this script.")
        print("pip install networkx matplotlib")
