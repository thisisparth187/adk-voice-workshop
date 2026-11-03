"""
Group D - Problem 3: Operations on Binary Search Tree (BST)
Operations: Insertion, Deletion, Search, Display
"""

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if not node:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if not node or node.key == key:
            return node
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def _min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if not node:
            return node

        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left

            temp = self._min_value_node(node.right)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key)

        return node

    def display_inorder(self, node=None):
        if node is None:
            node = self.root
        if node:
            if node.left: self.display_inorder(node.left)
            print(node.key, end=" ")
            if node.right: self.display_inorder(node.right)


if __name__ == "__main__":
    bst = BinarySearchTree()
    for val in [50, 30, 20, 40, 70, 60, 80]:
        bst.insert(val)

    print("Inorder traversal:")
    bst.display_inorder()
    print("\n\nDelete 20")
    bst.delete(20)
    bst.display_inorder()
    print()