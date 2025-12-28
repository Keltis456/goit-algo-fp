import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="Binary Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


def generate_color_gradient(n, start_color=(0, 0, 128), end_color=(173, 216, 230)):
    if n <= 1:
        return [f"#{start_color[0]:02x}{start_color[1]:02x}{start_color[2]:02x}"]

    colors = []
    for i in range(n):
        ratio = i / (n - 1)
        r = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
        g = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
        b = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)
        colors.append(f"#{r:02x}{g:02x}{b:02x}")
    return colors


def count_nodes(root):
    if root is None:
        return 0
    return 1 + count_nodes(root.left) + count_nodes(root.right)


def bfs_traversal(root):
    if root is None:
        return []

    order = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        order.append(node)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return order


def dfs_traversal(root):
    if root is None:
        return []

    order = []
    stack = [root]

    while stack:
        node = stack.pop()
        order.append(node)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return order


def visualize_traversal(root, traversal_type="bfs"):
    if traversal_type == "bfs":
        order = bfs_traversal(root)
        title = "BFS (Breadth-First Search) Traversal"
    else:
        order = dfs_traversal(root)
        title = "DFS (Depth-First Search) Traversal"

    colors = generate_color_gradient(len(order))

    for i, node in enumerate(order):
        node.color = colors[i]

    print(f"{title}:")
    print(f"Order: {' -> '.join([str(node.val) for node in order])}")
    print(f"Colors: dark (#{0:02x}{0:02x}{128:02x}) to light (#add8e6)")

    draw_tree(root, title)


def create_sample_tree():
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)
    root.right.left = Node(6)
    root.right.right = Node(7)
    return root


def reset_colors(root, color="skyblue"):
    if root is None:
        return
    root.color = color
    reset_colors(root.left, color)
    reset_colors(root.right, color)


if __name__ == "__main__":
    print("=== Task 5: Binary Tree Traversal Visualization ===\n")

    root = create_sample_tree()

    print("Tree structure:")
    print("       1")
    print("      / \\")
    print("     2   3")
    print("    / \\ / \\")
    print("   4  5 6  7")
    print()

    print("1. BFS Traversal (using queue):")
    visualize_traversal(root, "bfs")

    reset_colors(root)

    print("\n2. DFS Traversal (using stack):")
    visualize_traversal(root, "dfs")

