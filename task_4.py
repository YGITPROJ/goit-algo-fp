# 
# 
# 
import uuid
import networkx as nx
import matplotlib.pyplot as plt
import heapq
# 
# 
# 

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color  # Аргумент для кольору вузла
        self.id = str(uuid.uuid4())  # Унікальний ідентифікатор

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        # Використання id та збереження значення вузла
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

def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.title("Візуалізація Бінарної Купи")
    plt.show()

def build_heap_tree(heap_list, index=0):
    """
    Рекурсивно будує дерево з масиву
    """
    if index >= len(heap_list):
        return None
    node = Node(heap_list[index])
    node.left = build_heap_tree(heap_list, 2 * index + 1)
    node.right = build_heap_tree(heap_list, 2 * index + 2)

    return node



def main():
    # звичайний список
    data = [15, 7, 9, 2, 7, 1, 7, 3]
    print("Початковий список:", data)

    # перетворення на купу
    heapq.heapify(data)
    print("Min-Heap (список):", data) 

    # дерево з купи для візуалізації
    heap_root = build_heap_tree(data)
    draw_tree(heap_root)

if __name__ == "__main__":
    main()