
# Hashing Using Hash Table

# Create hash table of size 10
SIZE = 10
hash_table = [[] for i in range(SIZE)]


# Hash function
def hash_function(key):
    return key % SIZE


# Insert element into hash table
def insert(key):
    index = hash_function(key)

    # Add key at calculated index
    hash_table[index].append(key)

    print(key, "Inserted at index", index)


# Search element in hash table
def search(key):
    index = hash_function(key)

    # Search key in the linked chain
    if key in hash_table[index]:
        print(key, "Found at index", index)
    else:
        print(key, "Not Found")


# Display hash table
def display():
    print("\nHash Table:")

    for i in range(SIZE):
        print(i, ":", hash_table[i])


# Main program
insert(10)
insert(20)
insert(25)
insert(35)
insert(15)

display()

search(25)
search(50)
