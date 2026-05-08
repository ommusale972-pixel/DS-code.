class TreeNode:
    def __init__(self, d):
        self.data = d
        self.left = None
        self.right = None


def countNodes(root):
    if root is None:
        return 0
    return 1 + countNodes(root.left) + countNodes(root.right)


def countLeafNode(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return countLeafNode(root.left) + countLeafNode(root.right)


def sumBinaryTree(root):
    if root is None:
        return 0
    return root.data + sumBinaryTree(root.left) + sumBinaryTree(root.right)


def countTwoChildNode(root):
    if root is None:
        return 0
    count = 0
    if root.left is not None and root.right is not None:
        count = 1
    return count + countTwoChildNode(root.left) + countTwoChildNode(root.right)


def countOneChildNode(root):
    if root is None:
        return 0
    count = 0
    if (root.left is not None and root.right is None) or \
       (root.left is None and root.right is not None):
        count = 1
    return count + countOneChildNode(root.left) + countOneChildNode(root.right)


def heightOfBinaryTree(root):
    if root is None:
        return 0
    return 1 + max(heightOfBinaryTree(root.left), heightOfBinaryTree(root.right))


# Creating Binary Tree
root = TreeNode(5)
root.left = TreeNode(4)
root.right = TreeNode(1)
root.left.left = TreeNode(8)
root.left.right = TreeNode(5)
root.right.left = TreeNode(7)
root.right.right = TreeNode(3)
root.right.right.right = TreeNode(3)

# Printing Results
print("Total Nodes:", countNodes(root))
print("Leaf Nodes:", countLeafNode(root))
print("Sum of Nodes:", sumBinaryTree(root))
print("Nodes with Two Children:", countTwoChildNode(root))
print("Nodes with One Child:", countOneChildNode(root))
print("Height of Tree:", heightOfBinaryTree(root))