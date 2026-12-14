#Stack Using Linked List

# Create a node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Push operation
    def push(self, data):
        new_node = Node(data)

        new_node.next = self.top
        self.top = new_node

        print(data, "Pushed into stack")

    # Pop operation
    def pop(self):
        if self.top is None:
            print("Stack is Empty")
            return

        print("Popped element:", self.top.data)

        self.top = self.top.next

    # Peek operation
    def peek(self):
        if self.top is None:
            print("Stack is Empty")
        else:
            print("Top element:", self.top.data)

    # Display stack
    def display(self):
        temp = self.top

        print("Stack elements:")

        while temp:
            print(temp.data)
            temp = temp.next


# Main program
s = Stack()

s.push(10)
s.push(20)
s.push(30)

s.display()

s.peek()

s.pop()

s.display()
