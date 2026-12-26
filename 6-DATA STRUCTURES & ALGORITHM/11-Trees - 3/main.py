
class TreeNode:

    def __init__(self, x):
        self.data = x
        self.leftChild = None
        self.rightChild = None


# Inorder Traversal: Left, Root, Right
def InOrderTraversal(root):

    if root is not None:

        if root.leftChild is not None:
            InOrderTraversal(root.leftChild)

        print(root.data)

        if root.rightChild is not None:
            InOrderTraversal(root.rightChild)


# Insert a node
def Insert(root, k):

    if root == None:
        return TreeNode(k)

    if root.data > k:
        root.leftChild = Insert(root.leftChild, k)

    else:
        root.rightChild = Insert(root.rightChild, k)

    return root


# Find the Inorder Successor
def InorderSuccessor(root):

    current = root

    while current.leftChild is not None:
        current = current.leftChild

    return current


# Delete a node from BST
def delete(root, key):

    if root is None:
        return root

    if key < root.data:
        root.leftChild = delete(root.leftChild, key)

    elif key > root.data:
        root.rightChild = delete(root.rightChild, key)

    else:

        # Root has only right child
        if root.leftChild is None:
            temp = root.rightChild
            root = None
            return temp

        # Root has only left child
        elif root.rightChild is None:
            temp = root.leftChild
            root = None
            return temp

        # Root has two children
        else:
            temp = InorderSuccessor(root.rightChild)

            root.data = temp.data

            root.rightChild = delete(root.rightChild, temp.data)

    return root


# Main program
n = int(input("Enter the number of elements you want in the tree - "))

root = None

for i in range(n):

    x = int(input("Enter the node value - "))
    root = Insert(root, x)


# Display original BST
print("Original Tree:")
InOrderTraversal(root)


# Delete a node
key = int(input("Enter the key to be deleted - "))

root = delete(root, key)


# Display updated BST
print("Tree after deletion:")
InOrderTraversal(root)
