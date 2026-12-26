
class TreeNode:

    def __init__(self, data):

        self.data = data
        self.leftNode = None
        self.rightNode = None


# Inorder Traversal (Left, Root, Right)
def InorderTraversal(root):

    if root.leftNode != None:
        InorderTraversal(root.leftNode)

    print(root.data)

    if root.rightNode != None:
        InorderTraversal(root.rightNode)


# Preorder Traversal (Root, Left, Right)
def PreorderTraversal(root):

    print(root.data)

    if root.leftNode != None:
        PreorderTraversal(root.leftNode)

    if root.rightNode != None:
        PreorderTraversal(root.rightNode)


# Postorder Traversal (Left, Right, Root)
def PostorderTraversal(root):

    if root.leftNode != None:
        PostorderTraversal(root.leftNode)

    if root.rightNode != None:
        PostorderTraversal(root.rightNode)

    print(root.data)


# Creating the Binary Tree

root = TreeNode(5)

root.leftNode = TreeNode(4)
root.leftNode.leftNode = TreeNode(2)

root.rightNode = TreeNode(8)
root.rightNode.leftNode = TreeNode(7)
root.rightNode.rightNode = TreeNode(9)


# Display Tree Traversals

print("Inorder Traversal:")
InorderTraversal(root)

print("Preorder Traversal:")
PreorderTraversal(root)

print("Postorder Traversal:")
PostorderTraversal(root)
