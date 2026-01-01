class Node:
    def __init__(self, data):
        self.data = data       # value stored
        self.left = None       # pointer to left child
        self.right = None      # pointer to right child

class BinarySearchTree:
    def __init__(self):
        self.root = None       # pointer to the top node

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, current_node, data):
        if data < current_node.data:
            if current_node.left is None:
                current_node.left = Node(data)
            else:
                self._insert_recursive(current_node.left, data)
        elif data > current_node.data:
            if current_node.right is None:
                current_node.right = Node(data)
            else:
                self._insert_recursive(current_node.right, data)
        # If data is equal, we skip insertion (no duplicates)

    def search(self, value):
        return self._search_recursive(self.root, value)

    def _search_recursive(self, current_node, value):
        if current_node is None:
            return False
        if current_node.data == value:
            return True
        elif value < current_node.data:
            return self._search_recursive(current_node.left, value)
        else:
            return self._search_recursive(current_node.right, value)

    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.data, end=" ")
            self.inorder(node.right)

    # Delete from BST
    def delete(self, value):
        self.root = self._delete_recursive(self.root, value)

    def _delete_recursive(self, current, value):
        if current is None:
            return None

        # Traverse to find node
        if value < current.data:
            current.left = self._delete_recursive(current.left, value)
        elif value > current.data:
            current.right = self._delete_recursive(current.right, value)
        else:
            # Case 1: No child
            if current.left is None and current.right is None:
                return None
            # Case 2: One child
            elif current.left is None:
                return current.right
            elif current.right is None:
                return current.left
            # Case 3: Two children
            else:
                successor = self._min_value_node(current.right)
                current.data = successor.data
                current.right = self._delete_recursive(current.right, successor.data)

        return current

    def _min_value_node(self, node):
        while node.left:
            node = node.left
        return node


# Create BST
bst = BinarySearchTree()
bst.insert(40)
bst.insert(20)
bst.insert(60)
bst.insert(10)
bst.insert(30)
bst.insert(50)
bst.insert(70)

print("Inorder Traversal:")
bst.inorder(bst.root)  # should print sorted numbers
print("\nInorder Traversal:")
bst.inorder(bst.root)  # should print sorted numbers

print("\nSearch 50:", bst.search(50))
print("Search 99:", bst.search(99))

print("\nInorder before deletion:") 
bst.inorder(bst.root)

bst.delete(20)  # delete node with two children
print("\nAfter deleting 20:")
bst.inorder(bst.root)

bst.delete(60)  # delete node with two children
print("\nAfter deleting 60:") 
bst.inorder(bst.root)

bst.delete(10)  # delete leaf node
print("\nAfter deleting 10:")
bst.inorder(bst.root)
print("\n")

