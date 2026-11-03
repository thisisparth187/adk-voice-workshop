"""
Group C - Problem 2: Hash Table with Linear Probing
Operations: Insert, Search, Delete, Display
"""

class HashTableLinearProbing:
    def __init__(self, size=10):
        self.size = size
        self.table = [None] * self.size
        self.DELETED = "<DELETED>"

    def _hash(self, key):
        return key % self.size

    def insert(self, key):
        index = self._hash(key)
        start_index = index

        while self.table[index] is not None and self.table[index] != self.DELETED:
            if self.table[index] == key:
                return  # Key already present
            index = (index + 1) % self.size
            if index == start_index:
                raise Exception("Hash Table Full")

        self.table[index] = key

    def search(self, key):
        index = self._hash(key)
        start_index = index

        while self.table[index] is not None:
            if self.table[index] == key:
                return index
            index = (index + 1) % self.size
            if index == start_index:
                break
        return -1

    def delete(self, key):
        index = self.search(key)
        if index != -1:
            self.table[index] = self.DELETED
            return True
        return False

    def display(self):
        for i, val in enumerate(self.table):
            print(f"Slot {i}: {val}")


if __name__ == "__main__":
    ht = HashTableLinearProbing(10)
    ht.insert(12)
    ht.insert(22)
    ht.insert(32)

    print("--- Hash Table State ---")
    ht.display()

    print("\nSearch 22:", ht.search(22))
    ht.delete(22)
    print("After deleting 22:")
    ht.display()