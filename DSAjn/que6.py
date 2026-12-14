
# Queue Using Linked List

# Create a node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Enqueue operation
    def enqueue(self, data):
        new_node = Node(data)

        # If queue is empty
        if self.rear is None:
            self.front = self.rear = new_node
            print(data, "Inserted")
            return

        # Insert node at rear
        self.rear.next = new_node
        self.rear = new_node

        print(data, "Inserted")

    # Dequeue operation
    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")
            return

        print("Deleted element:", self.front.data)

        self.front = self.front.next

        # If queue becomes empty
        if self.front is None:
            self.rear = None

    # Display queue
    def display(self):
        if self.front is None:
            print("Queue is Empty")
            return

        temp = self.front

        print("Queue elements:")

        while temp:
            print(temp.data, end=" ")
            temp = temp.next

        print()


# Main program
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()

q.dequeue()

q.display()
