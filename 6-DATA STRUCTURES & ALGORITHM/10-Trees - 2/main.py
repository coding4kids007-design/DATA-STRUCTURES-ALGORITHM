
class TreeNode:

    def __init__(self, x):

        self.data = x
        self.leftChild = None
        self.rightChild = None


# Inorder Traversal: Left, Root, Right
def InorderTraversal(root):

    if root is not None:

        if root.leftChild is not None:
            InorderTraversal(root.leftChild)

        print(root.data)

        if root.rightChild is not None:
            InorderTraversal(root.rightChild)


# Insert a node into the Binary Search Tree
def Insert(root, k):

    if root == None:
        return TreeNode(k)

    if root.data > k:

        root.leftChild = Insert(root.leftChild, k)

    else:

        root.rightChild = Insert(root.rightChild, k)

    return root


# Search for a key in the Binary Search Tree
def Search(root, key):

    if root.data == key:
        return root

    elif root.data > key and root.leftChild is not None:

        return Search(root.leftChild, key)

    elif root.data < key and root.rightChild is not None:

        return Search(root.rightChild, key)

    else:
        return -1


# Main program

n = int(input("Enter the number of elements you want in the tree - "))

root = None

for i in range(n):

    x = int(input("Enter the node value - "))

    root = Insert(root, x)


# Display elements in sorted order
InorderTraversal(root)


# Search for an element
key = int(input("Enter the key to be searched - "))

keyNode = Search(root, key)

if keyNode == -1:

    print("Key does not exist in the tree")

else:

    print("Key exists", keyNode.data)
