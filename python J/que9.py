
# Ticket Booking System using Thread Synchronization
# Import threading module
import threading

# Import time module
import time

# Total available tickets
available_tickets = 5

# Create lock object
lock = threading.Lock()

# Function to book tickets
def book_ticket(user, tickets):

    # Access global ticket variable
    global available_tickets

    # Acquire lock for synchronization
    with lock:

        print("\n", user, "is trying to book",
              tickets, "tickets")

        # Check ticket availability
        if available_tickets >= tickets:

            # Simulate booking process
            time.sleep(1)

            # Reduce available tickets
            available_tickets -= tickets

            print(user, "booking successful!")

            print("Remaining Tickets:",
                  available_tickets)

        else:

            # Display message if tickets unavailable
            print(user, "booking failed!")

            print("Not enough tickets available!")

# Create multiple user threads
t1 = threading.Thread(
    target=book_ticket,
    args=("User 1", 2)
)

t2 = threading.Thread(
    target=book_ticket,
    args=("User 2", 3)
)

t3 = threading.Thread(
    target=book_ticket,
    args=("User 3", 2)
)

t4 = threading.Thread(
    target=book_ticket,
    args=("User 4", 1)
)

# Start all threads
t1.start()
t2.start()
t3.start()
t4.start()

# Wait for all threads to finish
t1.join()
t2.join()
t3.join()
t4.join()

# Display final available tickets
print("\n----- FINAL BOOKING STATUS -----")

print("Available Tickets:", available_tickets)

print("Booking Process Completed!")
