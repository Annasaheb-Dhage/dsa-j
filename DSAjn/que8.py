
#  Reverse String Using Stack

# Create an empty stack
stack = []

# Accept string from user
string = input("Enter a string: ")

# Push each character into stack
for ch in string:
    stack.append(ch)

# Pop characters to reverse the string
reverse = ""

while len(stack) > 0:
    reverse += stack.pop()

# Display reversed string
print("Original String:", string)
print("Reversed String:", reverse)
