
# Circular Queue Using Array

class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    # Insert element into circular queue
    def insert(self, data):
        # Check whether queue is full
        if (self.rear + 1) % self.size == self.front:
            print("Queue is Full")
            return

        # Insert first element
        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = data

        print(data, "Inserted")

    # Delete element from queue
    def delete(self):
        if self.front == -1:
            print("Queue is Empty")
            return

        print("Deleted:", self.queue[self.front])

        # If only one element is present
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

    # Display queue elements
    def display(self):
        if self.front == -1:
            print("Queue is Empty")
            return

        print("Queue elements:")

        i = self.front

        while True:
            print(self.queue[i], end=" ")

            if i == self.rear:
                break

            i = (i + 1) % self.size

        print()


# Main program
q = CircularQueue(5)

q.insert(10)
q.insert(20)
q.insert(30)
q.insert(40)

q.display()

q.delete()

q.display()
