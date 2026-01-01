class Node:
    """
    A class to represent a node in a binary tree.
    Each node has a value, a left child, and a right child.
    """
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """
    A class to represent a binary tree.
    This example builds the tree manually for teaching purposes.
    """
    def __init__(self, root_data):
        self.root = Node(root_data)

    def insert_left(self, current_node, data):
        current_node.left = Node(data)
        return current_node.left

    def insert_right(self, current_node, data):
        current_node.right = Node(data)
        return current_node.right

    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.data, end=' ')
            self.inorder(node.right)

    def preorder(self, node):
        if node:
            print(node.data, end=' ')
            self.preorder(node.left)
            self.preorder(node.right)

    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.data, end=' ')

    def height(self, node):
        if node is None:
            return -1  # Height of empty tree is -1
        return 1 + max(self.height(node.left), self.height(node.right))

    def min_max(self, node):
        if node is None:
           return -1   # assuming the numbers are positive
        return max(node.data,self.min_max(node.left), self.min_max(node.right))


# ===============================
# Usage Example (Teaching Demo)
# ===============================

if __name__ == "__main__":
    # Create a binary tree
    tree = BinaryTree(1)

    # Manually insert nodes (can also be automated)
    n1_l  = tree.insert_left(tree.root, 2)
    n1_r  = tree.insert_right(tree.root, 3)
    n1_ll = tree.insert_left(n1_l, 4)
    n1_lr = tree.insert_right(n1_l, 5)
    n1_rl = tree.insert_left(n1_r, 6)
    n1_rr = tree.insert_right(n1_r, 7)
	
    n1_lll = tree.insert_left(n1_ll, 8)
    n1_lllr = tree.insert_right(n1_lll, 9)

    # Traversals
    print("Inorder Traversal:")
    tree.inorder(tree.root)
    print("\nPreorder Traversal:")
    tree.preorder(tree.root)
    print("\nPostorder Traversal:")
    tree.postorder(tree.root)

    # Tree Height
    print(f"\nHeight of tree: {tree.height(tree.root)}")

    # MinMax
    print(f"\n Maximum of tree: {tree.min_max(tree.root)}")

