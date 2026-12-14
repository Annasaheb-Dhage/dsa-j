
# Online Shopping Cart System
# Store products and their prices in dictionary
products = {
    "Laptop": 50000,
    "Mobile": 15000,
    "Mouse": 500,
    "Keyboard": 800,
    "Headphones": 1000
}

# Empty shopping cart
cart = {}

# Display menu continuously
while True:

    print("\n----- ONLINE SHOPPING -----")
    print("1. Display Products")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Checkout")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    # Display available products
    if choice == 1:

        print("\nAvailable Products:")

        for item, price in products.items():
            print(item, "Rs.", price)

    # Add product to cart
    elif choice == 2:

        item = input("Enter product name: ")

        if item in products:

            quantity = int(input("Enter quantity: "))

            if quantity > 0:
                cart[item] = cart.get(item, 0) + quantity
                print("Item added successfully!")
            else:
                print("Invalid quantity!")

        else:
            print("Product not available!")

    # Remove product from cart
    elif choice == 3:

        item = input("Enter product name: ")

        if item in cart:
            del cart[item]
            print("Item removed successfully!")
        else:
            print("Item not found!")

    # Calculate total bill
    elif choice == 4:

        total = 0

        print("\n----- SHOPPING BILL -----")

        # Calculate price of each item
        for item, quantity in cart.items():

            amount = products[item] * quantity

            print(item, "x", quantity, "=", amount)

            total += amount

        print("Total Amount:", total)

        # Apply 10% discount if total is above 1000
        if total > 1000:
            discount = total * 10 / 100
        else:
            discount = 0

        # Calculate final amount
        final_amount = total - discount

        print("Discount:", discount)
        print("Final Bill:", final_amount)

        break

    # Exit program
    elif choice == 5:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice!")
