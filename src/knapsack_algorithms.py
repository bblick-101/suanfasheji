import random
import time
import sys

class Item:
    def __init__(self, index, weight, value):
        self.index = index
        self.weight = weight
        self.value = value
    
    def __repr__(self):
        return f"Item(index={self.index}, weight={self.weight}, value={self.value})"

def generate_items(n):
    items = []
    for i in range(n):
        weight = random.randint(1, 100)
        value = round(random.uniform(100, 1000), 2)
        items.append(Item(i + 1, weight, value))
    return items

class KnapsackAlgorithms:
    def brute_force(self, items, capacity):
        n = len(items)
        max_value = 0
        best_selection = []
        
        for mask in range(0, 1 << n):
            total_weight = 0
            total_value = 0
            selection = []
            
            for i in range(n):
                if mask & (1 << i):
                    total_weight += items[i].weight
                    total_value += items[i].value
                    selection.append(items[i].index)
            
            if total_weight <= capacity and total_value > max_value:
                max_value = total_value
                best_selection = selection
        
        return max_value, best_selection
    
    def dynamic_programming(self, items, capacity):
        n = len(items)
        dp = [[0] * (capacity + 1) for _ in range(n + 1)]
        
        for i in range(1, n + 1):
            for w in range(capacity + 1):
                if items[i - 1].weight <= w:
                    dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - items[i - 1].weight] + items[i - 1].value)
                else:
                    dp[i][w] = dp[i - 1][w]
        
        max_value = dp[n][capacity]
        best_selection = []
        w = capacity
        
        for i in range(n, 0, -1):
            if dp[i][w] != dp[i - 1][w]:
                best_selection.append(items[i - 1].index)
                w -= items[i - 1].weight
        
        best_selection.reverse()
        return max_value, best_selection
    
    def greedy(self, items, capacity):
        items_sorted = sorted(items, key=lambda x: x.value / x.weight, reverse=True)
        
        total_weight = 0
        total_value = 0
        best_selection = []
        
        for item in items_sorted:
            if total_weight + item.weight <= capacity:
                total_weight += item.weight
                total_value += item.value
                best_selection.append(item.index)
        
        return total_value, sorted(best_selection)
    
    def backtracking(self, items, capacity):
        n = len(items)
        max_value = [0]
        best_selection = [[]]
        
        def backtrack(index, current_weight, current_value, selection):
            if current_weight > capacity:
                return
            
            if current_value > max_value[0]:
                max_value[0] = current_value
                best_selection[0] = selection.copy()
            
            if index >= n:
                return
            
            selection.append(items[index].index)
            backtrack(index + 1, current_weight + items[index].weight, current_value + items[index].value, selection)
            selection.pop()
            
            backtrack(index + 1, current_weight, current_value, selection)
        
        backtrack(0, 0, 0, [])
        return max_value[0], best_selection[0]

def test_knapsack_algorithms():
    capacities = [10000, 100000]
    sizes = [1000, 2000, 3000, 5000]
    results = []
    
    for capacity in capacities:
        print(f"\n=== Testing with capacity {capacity} ===")
        for size in sizes:
            items = generate_items(size)
            
            print(f"\nItems: {size}")
            
            start_time = time.time()
            bf_value, bf_selection = KnapsackAlgorithms().dynamic_programming(items, capacity)
            bf_time = (time.time() - start_time) * 1000
            print(f"DP: Value={bf_value:.2f}, Time={bf_time:.2f}ms, Items selected={len(bf_selection)}")
            
            start_time = time.time()
            greedy_value, greedy_selection = KnapsackAlgorithms().greedy(items, capacity)
            greedy_time = (time.time() - start_time) * 1000
            print(f"Greedy: Value={greedy_value:.2f}, Time={greedy_time:.2f}ms, Items selected={len(greedy_selection)}")
            
            if size <= 20:
                start_time = time.time()
                brute_value, brute_selection = KnapsackAlgorithms().brute_force(items, capacity)
                brute_time = (time.time() - start_time) * 1000
                print(f"Brute: Value={brute_value:.2f}, Time={brute_time:.2f}ms, Items selected={len(brute_selection)}")
                
                start_time = time.time()
                back_value, back_selection = KnapsackAlgorithms().backtracking(items, capacity)
                back_time = (time.time() - start_time) * 1000
                print(f"Backtrack: Value={back_value:.2f}, Time={back_time:.2f}ms, Items selected={len(back_selection)}")
            
            results.append({
                'capacity': capacity,
                'size': size,
                'dp_value': bf_value,
                'dp_time': bf_time,
                'greedy_value': greedy_value,
                'greedy_time': greedy_time
            })
    
    return results

if __name__ == "__main__":
    pass