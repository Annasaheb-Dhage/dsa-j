
#Singly Linked List

# Create a node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Insert node at beginning
    def insert_begin(self, data):
        new_node = Node(data)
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

    # Insert node at specific position (1-based)
    def insert_position(self, data, pos):
        new_node = Node(data)

        if pos < 1:
            print("Invalid position")
            return

        if pos == 1:
            new_node.next = self.head
            self.head = new_node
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

        new_node.next = temp.next
        temp.next = new_node

    # Display linked list
    def display(self):
        temp = self.head

        if temp is None:
            print("Linked List is empty")
            return

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # Search an element
    def search(self, key):
        temp = self.head
        pos = 1

        while temp:
            if temp.data == key:
                print("Element found at position", pos)
                return
            temp = temp.next
            pos += 1

        print("Element not found")


# Main program
ll = SinglyLinkedList()

ll.insert_begin(10)
ll.insert_end(20)
ll.insert_end(30)
ll.insert_position(15, 2)

print("Linked List:")
ll.display()

ll.search(20)
