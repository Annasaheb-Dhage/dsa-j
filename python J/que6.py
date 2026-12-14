
# Multithreading with Synchronization
# Import threading module
import threading

# Create lock object
lock = threading.Lock()

# Function to print ascending numbers
def ascending():

    # Acquire lock before printing
    with lock:

        print("\nAscending Order:")

        for i in range(1, 11):
            print(i, end=" ")

        print()

# Function to print descending numbers
def descending():

    # Acquire lock before printing
    with lock:

        print("\nDescending Order:")

        for i in range(10, 0, -1):
            print(i, end=" ")

        print()

# Create first thread
t1 = threading.Thread(target=ascending)

# Create second thread
t2 = threading.Thread(target=descending)

# Start both threads
t1.start()
t2.start()

# Wait until both threads finish
t1.join()
t2.join()

# Display completion message
print("\nBoth threads completed successfully!")
