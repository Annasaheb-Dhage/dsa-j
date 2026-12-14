
#Binary Search Tree

# Create a node
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Insert element into BST
def insert(root, data):

    # Create new node if root is empty
    if root is None:
        return Node(data)

    # Insert smaller element into left subtree
    if data < root.data:
        root.left = insert(root.left, data)

    # Insert greater element into right subtree
    elif data > root.data:
        root.right = insert(root.right, data)

    return root


# Inorder traversal
def inorder(root):

    if root is not None:

        # Visit left subtree
        inorder(root.left)

        # Display root node
        print(root.data, end=" ")

        # Visit right subtree
        inorder(root.right)


# Main program
root = None

# Insert elements into BST
root = insert(root, 50)
root = insert(root, 30)
root = insert(root, 70)
root = insert(root, 20)
root = insert(root, 40)
root = insert(root, 60)
root = insert(root, 80)

# Display BST
print("BST Inorder Traversal:")
inorder(root)

print()
