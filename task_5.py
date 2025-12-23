#
#
#
import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

#
#
#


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
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="Binary Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(
        tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors
    )
    plt.title(title)
    plt.show()


def generate_color(index, total_steps):
    """
    Генерує градієнт від темного до світлого.
    """
    r_start, g_start, b_start = 18, 150, 240
    r_end, g_end, b_end = 230, 245, 255
    if total_steps <= 1:
        ratio = 0
    else:
        ratio = index / (total_steps - 1)
    r = int(r_start + (r_end - r_start) * ratio)
    g = int(g_start + (g_end - g_start) * ratio)
    b = int(b_start + (b_end - b_start) * ratio)
    return f"#{r:02X}{g:02X}{b:02X}"


def dfs_visualize(root):
    if not root:
        return

    visited_order = []
    stack = [root]

    while stack:
        node = stack.pop()
        visited_order.append(node)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    total_nodes = len(visited_order)
    for i, node in enumerate(visited_order):
        node.color = generate_color(i, total_nodes)

    draw_tree(root, title=f"DFS (Depth-First Search) - Стек")


def bfs_visualize(root):
    if not root:
        return

    visited_order = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        visited_order.append(node)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    total_nodes = len(visited_order)
    for i, node in enumerate(visited_order):
        node.color = generate_color(i, total_nodes)

    draw_tree(root, title=f"BFS (Breadth-First Search) - Черга")


def main():
    root = Node(0)
    root.left = Node(1)
    root.right = Node(2)
    root.left.left = Node(3)
    root.left.right = Node(4)
    root.right.left = Node(5)
    root.right.right = Node(6)

    root.left.left.left = Node(7)

    print("Візуалізація DFS")
    dfs_visualize(root)

    print("Візуалізація BFS")
    bfs_visualize(root)


if __name__ == "__main__":
    main()
