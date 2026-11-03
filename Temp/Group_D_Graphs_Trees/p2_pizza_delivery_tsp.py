"""
Group D - Problem 2: Pizza Delivery Minimum Time (TSP via Bitmask DP)
"""

class PizzaDeliveryTSP:
    def __init__(self, num_locations, dist_matrix):
        self.n = num_locations
        self.dist = dist_matrix
        self.memo = {}

    def min_delivery_time(self, start_node=0):
        all_visited_mask = (1 << self.n) - 1

        def tsp(mask, curr):
            if mask == all_visited_mask:
                return self.dist[curr][start_node]

            state = (mask, curr)
            if state in self.memo:
                return self.memo[state]

            ans = float('inf')
            for next_loc in range(self.n):
                if not (mask & (1 << next_loc)):
                    new_time = self.dist[curr][next_loc] + tsp(mask | (1 << next_loc), next_loc)
                    ans = min(ans, new_time)

            self.memo[state] = ans
            return ans

        return tsp(1 << start_node, start_node)


if __name__ == "__main__":
    # Distance/Time Matrix between 4 locations (Shop is 0)
    dist_matrix = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]

    solver = PizzaDeliveryTSP(4, dist_matrix)
    print("Minimum travel time to deliver to all locations and return:", solver.min_delivery_time(0))