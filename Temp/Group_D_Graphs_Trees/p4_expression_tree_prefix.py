"""
Group D - Problem 4: Expression Tree from Prefix Expression & Non-Recursive Postorder
"""

class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class ExpressionTree:
    @staticmethod
    def is_operator(c):
        return c in ['+', '-', '*', '/', '^']

    def build_from_prefix(self, prefix_str):
        stack = []
        for char in reversed(prefix_str):
            node = TreeNode(char)
            if not self.is_operator(char):
                stack.append(node)
            else:
                node.left = stack.pop()
                node.right = stack.pop()
                stack.append(node)
        return stack.pop()

    def postorder_non_recursive(self, root):
        if not root:
            return []

        stack1 = [root]
        stack2 = []
        result = []

        while stack1:
            curr = stack1.pop()
            stack2.append(curr)

            if curr.left:
                stack1.append(curr.left)
            if curr.right:
                stack1.append(curr.right)

        while stack2:
            result.append(stack2.pop().val)
        return result

    def delete_tree(self, root):
        if not root:
            return None
        root.left = self.delete_tree(root.left)
        root.right = self.delete_tree(root.right)
        del root
        return None


if __name__ == "__main__":
    prefix = "+--a*bc/def"
    et = ExpressionTree()
    root = et.build_from_prefix(prefix)

    print("Non-recursive Post-order Traversal:", "".join(et.postorder_non_recursive(root)))
    root = et.delete_tree(root)
    print("Tree deleted successfully.")