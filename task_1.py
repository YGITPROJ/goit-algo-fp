class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # 1
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    # 2
    def insertion_sort(self):
        sorted_head = None
        current = self.head
        while current:
            next_node = current.next
            if sorted_head is None or sorted_head.data >= current.data:
                current.next = sorted_head
                sorted_head = current
            else:
                search = sorted_head
                while search.next and search.next.data < current.data:
                    search = search.next
                current.next = search.next
                search.next = current

            current = next_node

        self.head = sorted_head


# 3
def merge_sorted_lists(list1, list2):
    dummy = Node(0)
    tail = dummy

    p1 = list1.head
    p2 = list2.head

    while p1 and p2:
        if p1.data <= p2.data:
            tail.next = p1
            p1 = p1.next
        else:
            tail.next = p2
            p2 = p2.next
        tail = tail.next
    if p1:
        tail.next = p1
    elif p2:
        tail.next = p2
    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list


def main():
    print("1 реверсування")
    ll = LinkedList()
    ll.insert_at_end(1)
    ll.insert_at_end(2)
    ll.insert_at_end(3)
    ll.insert_at_end(4)
    print("Початковий список:")
    ll.print_list()

    ll.reverse()
    print("Реверсований список:")
    ll.print_list()

    print("\n2 сортування")
    ll_sort = LinkedList()
    ll_sort.insert_at_end(4)
    ll_sort.insert_at_end(2)
    ll_sort.insert_at_end(1)
    ll_sort.insert_at_end(3)
    print("Несортований список:")
    ll_sort.print_list()

    ll_sort.insertion_sort()
    print("Відсортований список:")
    ll_sort.print_list()

    print("\n3 об'єднання списків")
    # Створимо два відсортовані списки
    l1 = LinkedList()
    l1.insert_at_end(1)
    l1.insert_at_end(3)
    l1.insert_at_end(5)

    l2 = LinkedList()
    l2.insert_at_end(2)
    l2.insert_at_end(4)
    l2.insert_at_end(6)

    print("Список 1:")
    l1.print_list()
    print("Список 2:")
    l2.print_list()

    merged = merge_sorted_lists(l1, l2)
    print("Об'єднаний відсортований список:")
    merged.print_list()


if __name__ == "__main__":
    main()
