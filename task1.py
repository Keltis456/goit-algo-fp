class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def print_list(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements) if elements else "Empty list"

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def insertion_sort(self):
        if not self.head or not self.head.next:
            return

        sorted_head = None
        current = self.head

        while current:
            next_node = current.next

            if not sorted_head or sorted_head.data >= current.data:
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


def merge_sorted_lists(list1, list2):
    dummy = Node(0)
    tail = dummy

    a = list1.head
    b = list2.head

    while a and b:
        if a.data <= b.data:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    if a:
        tail.next = a
    if b:
        tail.next = b

    merged = LinkedList()
    merged.head = dummy.next
    return merged


if __name__ == "__main__":
    print("=== Task 1: Singly Linked List Operations ===\n")

    print("1. Reverse a linked list:")
    ll = LinkedList()
    for val in [1, 2, 3, 4, 5]:
        ll.append(val)
    print(f"   Original: {ll.print_list()}")
    ll.reverse()
    print(f"   Reversed: {ll.print_list()}")

    print("\n2. Sort a linked list (Insertion Sort):")
    ll2 = LinkedList()
    for val in [64, 34, 25, 12, 22, 11, 90]:
        ll2.append(val)
    print(f"   Original: {ll2.print_list()}")
    ll2.insertion_sort()
    print(f"   Sorted:   {ll2.print_list()}")

    print("\n3. Merge two sorted linked lists:")
    ll3 = LinkedList()
    for val in [1, 3, 5, 7]:
        ll3.append(val)
    ll4 = LinkedList()
    for val in [2, 4, 6, 8]:
        ll4.append(val)
    print(f"   List 1: {ll3.print_list()}")
    print(f"   List 2: {ll4.print_list()}")
    merged = merge_sorted_lists(ll3, ll4)
    print(f"   Merged: {merged.print_list()}")

