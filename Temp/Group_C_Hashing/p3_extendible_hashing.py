"""
Group C - Problem 3: Extendible Hashing
Operations: Insert, Search, Delete
"""

class Bucket:
    def __init__(self, capacity, local_depth):
        self.capacity = capacity
        self.local_depth = local_depth
        self.map = {}

    def is_full(self):
        return len(self.map) >= self.capacity


class ExtendibleHashTable:
    def __init__(self, bucket_capacity=2):
        self.global_depth = 1
        self.bucket_capacity = bucket_capacity
        self.directory = [Bucket(bucket_capacity, 1), Bucket(bucket_capacity, 1)]

    def _hash(self, key):
        return key & ((1 << self.global_depth) - 1)

    def insert(self, key, value):
        index = self._hash(key)
        target_bucket = self.directory[index]

        if not target_bucket.is_full() or key in target_bucket.map:
            target_bucket.map[key] = value
            return

        self._split(index)
        self.insert(key, value)

    def _split(self, index):
        old_bucket = self.directory[index]

        if old_bucket.local_depth == self.global_depth:
            self.directory += self.directory
            self.global_depth += 1

        old_bucket.local_depth += 1
        new_bucket = Bucket(self.bucket_capacity, old_bucket.local_depth)

        items = list(old_bucket.map.items())
        old_bucket.map.clear()

        bit_check = 1 << (old_bucket.local_depth - 1)
        for i in range(len(self.directory)):
            if self.directory[i] == old_bucket:
                if i & bit_check:
                    self.directory[i] = new_bucket

        for k, v in items:
            target = self.directory[k & ((1 << self.global_depth) - 1)]
            target.map[k] = v

    def search(self, key):
        index = self._hash(key)
        return self.directory[index].map.get(key, None)

    def delete(self, key):
        index = self._hash(key)
        if key in self.directory[index].map:
            del self.directory[index].map[key]
            return True
        return False


if __name__ == "__main__":
    eht = ExtendibleHashTable(bucket_capacity=2)
    eht.insert(4, "Data_4")
    eht.insert(12, "Data_12")
    eht.insert(20, "Data_20")

    print("Search 12:", eht.search(12))
    print("Delete 12:", eht.delete(12))
    print("Search 12 after delete:", eht.search(12))