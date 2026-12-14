
# Doubly Linked List

# Create a node
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert node at beginning
    def insert_begin(self, data):
        new_node = Node(data)

        if self.head:
            self.head.prev = new_node

        new_node.next = self.head
        self.head = new_node

    # Insert node at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    # Insert node at specific position (1-based)
    def insert_position(self, data, pos):
        if pos < 1:
            print("Invalid position")
            return

        if pos == 1:
            self.insert_begin(data)
            return

        temp = self.head

        for i in range(pos - 2):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next

        if temp is None:
            print("Invalid position")
            return

        new_node = Node(data)
        new_node.next = temp.next
        new_node.prev = temp

        if temp.next:
            temp.next.prev = new_node

        temp.next = new_node

    # Delete node from specific position
    def delete_position(self, pos):
        if self.head is None or pos < 1:
            print("Invalid position")
            return

        temp = self.head

        if pos == 1:
            self.head = temp.next

            if self.head:
                self.head.prev = None

            return

        for i in range(pos - 1):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next

        if temp is None:
            print("Invalid position")
            return

        if temp.prev:
            temp.prev.next = temp.next

        if temp.next:
            temp.next.prev = temp.prev

    # Display linked list
    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")


# Main program
dll = DoublyLinkedList()

dll.insert_begin(10)
dll.insert_end(20)
dll.insert_end(30)
dll.insert_position(15, 2)

print("Doubly Linked List:")
dll.display()

dll.delete_position(2)

print("After deletion:")
dll.display()
