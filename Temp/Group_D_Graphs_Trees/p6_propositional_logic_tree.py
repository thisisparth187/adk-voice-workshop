"""
Group D - Problem 6: Propositional Calculus Expression Tree Construction
"""

import re

class LogicNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class PropositionalTreeBuilder:
    def parse_expression(self, expr):
        expr = expr.replace(" ", "")

        def _parse(tokens):
            if not tokens:
                return None

            if tokens[0] == '(':
                balance = 0
                for i, t in enumerate(tokens):
                    if t == '(': balance += 1
                    elif t == ')': balance -= 1
                    if balance == 0:
                        return _parse(tokens[1:i])

            if tokens[0] == '~':
                node = LogicNode('~')
                node.right = _parse(tokens[1:])
                return node

            for op in ['<->', '->', '|', '&']:
                balance = 0
                for i in range(len(tokens) - 1, -1, -1):
                    if tokens[i] == ')': balance += 1
                    elif tokens[i] == '(': balance -= 1
                    elif balance == 0 and tokens[i] == op:
                        node = LogicNode(op)
                        node.left = _parse(tokens[:i])
                        node.right = _parse(tokens[i+1:])
                        return node

            return LogicNode("".join(tokens))

        tokens = re.findall(r'<->|->|[()~&|]|[A-Za-z]+', expr)
        return _parse(tokens)

    def inorder(self, root):
        if root:
            if root.left: self.inorder(root.left)
            print(root.val, end=" ")
            if root.right: self.inorder(root.right)


if __name__ == "__main__":
    builder = PropositionalTreeBuilder()
    expr = "(P & Q) -> (~R)"
    root = builder.parse_expression(expr)
    print("Inorder Traversal of Constructed Logic Tree:")
    builder.inorder(root)
    print()