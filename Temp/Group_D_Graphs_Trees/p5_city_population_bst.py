"""
Group D - Problem 5: City Population BST
"""

class CityNode:
    def __init__(self, name, population):
        self.name = name
        self.population = population
        self.left = None
        self.right = None


class CityBST:
    def __init__(self):
        self.root = None

    def insert(self, name, population):
        self.root = self._insert(self.root, name, population)

    def _insert(self, node, name, population):
        if not node:
            return CityNode(name, population)
        if name.lower() < node.name.lower():
            node.left = self._insert(node.left, name, population)
        elif name.lower() > node.name.lower():
            node.right = self._insert(node.right, name, population)
        else:
            node.population = population
        return node

    def update_population(self, name, new_pop):
        city_node = self._search(self.root, name)
        if city_node:
            city_node.population = new_pop
            return True
        return False

    def _search(self, node, name):
        if not node or node.name.lower() == name.lower():
            return node
        if name.lower() < node.name.lower():
            return self._search(node.left, name)
        return self._search(node.right, name)

    def display_ascending(self, node):
        if node:
            self.display_ascending(node.left)
            print(f"City: {node.name:<12} Population: {node.population}")
            self.display_ascending(node.right)

    def display_descending(self, node):
        if node:
            self.display_descending(node.right)
            print(f"City: {node.name:<12} Population: {node.population}")
            self.display_descending(node.left)

    def get_max_comparisons(self, node):
        if not node:
            return 0
        left_h = self.get_max_comparisons(node.left)
        right_h = self.get_max_comparisons(node.right)
        return max(left_h, right_h) + 1


if __name__ == "__main__":
    cbst = CityBST()
    cities = [("Pune", 3100000), ("Mumbai", 12500000), ("Delhi", 11000000), ("Bangalore", 8400000)]
    for name, pop in cities:
        cbst.insert(name, pop)

    print("Ascending Order:")
    cbst.display_ascending(cbst.root)

    print("\nMax comparisons required to search:", cbst.get_max_comparisons(cbst.root))