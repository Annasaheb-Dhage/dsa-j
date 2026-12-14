
# Movie Ticket Booking System
# Create custom exception
class SeatsNotAvailableError(Exception):
    pass


# Store movie names, prices and available seats
movies = {
    "Etha": {"price": 250, "seats": 10},
    "Matrubhumi": {"price": 200, "seats": 8},
    "Chava": {"price": 150, "seats": 5}
}


# Display available movies
print("----- AVAILABLE MOVIES -----")

for name, details in movies.items():

    print(name, "Price:", details["price"],
          "Seats:", details["seats"])


# Accept movie name
movie_name = input("\nEnter movie name: ")

try:

    # Check whether movie exists
    if movie_name not in movies:
        raise ValueError("Movie not found!")

    # Accept number of tickets
    tickets = int(input("Enter number of tickets: "))

    if tickets <= 0:
        raise ValueError("Invalid ticket quantity!")

    # Check seat availability
    if tickets > movies[movie_name]["seats"]:

        raise SeatsNotAvailableError(
            "Sorry! Seats are not available."
        )

    # Calculate total price
    price = movies[movie_name]["price"]

    total = tickets * price

    # Update available seats
    movies[movie_name]["seats"] -= tickets

    # Display booking summary
    print("\n----- BOOKING SUMMARY -----")

    print("Movie Name:", movie_name)
    print("Number of Tickets:", tickets)
    print("Ticket Price:", price)
    print("Total Price:", total)

    print("Booking Successful!")

except SeatsNotAvailableError as e:

    print("Booking Error:", e)

except ValueError as e:

    print("Input Error:", e)
