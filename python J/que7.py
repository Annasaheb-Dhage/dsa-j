
# Student Record CRUD Using MongoDB

# Import MongoClient
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Check MongoDB connection
try:
    client.admin.command("ping")
    print("MongoDB Connected Successfully!")
except Exception as e:
    print("MongoDB Connection Failed:", e)
    exit()

# Create database
db = client["CollegeDB"]

# Create students collection
students = db["students"]

# Prevent duplicate roll numbers
students.create_index("roll", unique=True)


# Function to insert student
def insert_student():

    roll = int(input("Enter roll number: "))
    name = input("Enter student name: ")

    # Accept marks as a list
    marks = list(map(int, input(
        "Enter marks separated by spaces: ").split()))

    # Create student document
    student = {
        "roll": roll,
        "name": name,
        "marks": marks
    }

    try:
        # Insert document into collection
        students.insert_one(student)
        print("Student inserted successfully!")

    except Exception as e:
        print("Error inserting student:", e)


# Function to fetch student
def fetch_student():

    roll = int(input("Enter roll number: "))

    # Search student using roll number
    student = students.find_one({"roll": roll})

    if student:
        print("\nStudent Record:")
        print("Roll:", student["roll"])
        print("Name:", student["name"])
        print("Marks:", student["marks"])

    else:
        print("Student not found!")


# Function to update marks
def update_student():

    roll = int(input("Enter roll number: "))

    # Accept updated marks
    marks = list(map(int, input(
        "Enter new marks: ").split()))

    # Update marks using update_one
    result = students.update_one(
        {"roll": roll},
        {"$set": {"marks": marks}}
    )

    if result.matched_count > 0:
        print("Student marks updated successfully!")
    else:
        print("Student not found!")


# Function to delete student
def delete_student():

    roll = int(input("Enter roll number: "))

    # Delete student using roll number
    result = students.delete_one({"roll": roll})

    if result.deleted_count > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Main menu
while True:

    print("\n----- STUDENT MANAGEMENT SYSTEM -----")

    print("1. Insert Student")
    print("2. Fetch Student")
    print("3. Update Student Marks")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        insert_student()

    elif choice == "2":
        fetch_student()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you!")
        client.close()
        break

    else:
        print("Invalid choice!")
