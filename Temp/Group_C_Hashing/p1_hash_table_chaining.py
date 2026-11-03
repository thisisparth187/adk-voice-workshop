"""
Group C - Problem 1: Hash Table with Chaining (Division Method)
Operations: Insert(key, value), Search(key), Delete(key)
"""

class HashTableChaining:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def _hash(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self._hash(key)
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                return
        self.table[index].append([key, value])

    def search(self, key):
        index = self._hash(key)
        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key):
        index = self._hash(key)
        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                del self.table[index][i]
                return True
        return False

    def display(self):
        for i, bucket in enumerate(self.table):
            print(f"Bucket {i}: {bucket}")


if __name__ == "__main__":
    ht = HashTableChaining(10)
    ht.insert(10, "Value_10")
    ht.insert(20, "Value_20")
    ht.insert(15, "Value_15")
    
    print("--- Hash Table State ---")
    ht.display()
    
    print("\nSearch 20:", ht.search(20))
    print("Delete 20:", ht.delete(20))
    print("Search 20 after deletion:", ht.search(20))