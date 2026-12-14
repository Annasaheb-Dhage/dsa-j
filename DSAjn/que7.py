
# Static Circular Queue Using Array

# Define maximum queue size
SIZE = 5

queue = [None] * SIZE

front = -1
rear = -1


# Insert element into circular queue
def insert(data):
    global front, rear

    # Check queue overflow
    if (rear + 1) % SIZE == front:
        print("Queue Overflow")
        return

    # Insert first element
    if front == -1:
        front = 0

    rear = (rear + 1) % SIZE
    queue[rear] = data

    print(data, "Inserted")


# Delete element from circular queue
def delete():
    global front, rear

    # Check queue underflow
    if front == -1:
        print("Queue Underflow")
        return

    print("Deleted element:", queue[front])

    # Reset queue if last element is deleted
    if front == rear:
        front = rear = -1
    else:
        front = (front + 1) % SIZE


# Display queue elements
def display():
    if front == -1:
        print("Queue is Empty")
        return

    print("Circular Queue:")

    i = front

    while True:
        print(queue[i], end=" ")

        if i == rear:
            break

        i = (i + 1) % SIZE

    print()


# Main program
insert(10)
insert(20)
insert(30)
insert(40)

display()

delete()

display()
