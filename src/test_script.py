import sys
import os
import json
import csv

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sorting_algorithms import SortingAlgorithms, generate_random_data
from knapsack_algorithms import KnapsackAlgorithms, generate_items
import time

def test_sorting():
    sizes = [10, 100, 1000, 2000, 5000, 10000]
    results = []
    
    for size in sizes:
        data = generate_random_data(size)
        sorter = SortingAlgorithms()
        
        bubble_data = data.copy()
        start_time = time.time()
        sorter.bubble_sort(bubble_data)
        bubble_time = (time.time() - start_time) * 1000
        bubble_compares = sorter.compare_count
        
        merge_data = data.copy()
        start_time = time.time()
        sorter.merge_sort(merge_data)
        merge_time = (time.time() - start_time) * 1000
        merge_compares = sorter.compare_count
        
        quick_data = data.copy()
        start_time = time.time()
        sorter.quick_sort(quick_data)
        quick_time = (time.time() - start_time) * 1000
        quick_compares = sorter.compare_count
        
        results.append({
            'size': size,
            'bubble_time_ms': bubble_time,
            'bubble_compares': bubble_compares,
            'merge_time_ms': merge_time,
            'merge_compares': merge_compares,
            'quick_time_ms': quick_time,
            'quick_compares': quick_compares
        })
        
        print(f"Sorting - Size {size}:")
        print(f"  Bubble: {bubble_time:.2f}ms, {bubble_compares} compares")
        print(f"  Merge: {merge_time:.2f}ms, {merge_compares} compares")
        print(f"  Quick: {quick_time:.2f}ms, {quick_compares} compares")
    
    return results

def test_knapsack():
    capacities = [10000, 100000]
    sizes = [1000, 2000, 3000, 5000]
    results = []
    
    for capacity in capacities:
        for size in sizes:
            items = generate_items(size)
            knapsack = KnapsackAlgorithms()
            
            start_time = time.time()
            dp_value, dp_selection = knapsack.dynamic_programming(items, capacity)
            dp_time = (time.time() - start_time) * 1000
            
            start_time = time.time()
            greedy_value, greedy_selection = knapsack.greedy(items, capacity)
            greedy_time = (time.time() - start_time) * 1000
            
            results.append({
                'capacity': capacity,
                'size': size,
                'dp_value': dp_value,
                'dp_time_ms': dp_time,
                'dp_items_selected': len(dp_selection),
                'greedy_value': greedy_value,
                'greedy_time_ms': greedy_time,
                'greedy_items_selected': len(greedy_selection)
            })
            
            print(f"Knapsack - Capacity {capacity}, Items {size}:")
            print(f"  DP: Value={dp_value:.2f}, Time={dp_time:.2f}ms, Items={len(dp_selection)}")
            print(f"  Greedy: Value={greedy_value:.2f}, Time={greedy_time:.2f}ms, Items={len(greedy_selection)}")
    
    return results

def save_to_csv(data, filename):
    if not data:
        return
    
    keys = data[0].keys()
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)

def save_to_json(data, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def main():
    print("=== Testing Sorting Algorithms ===")
    sorting_results = test_sorting()
    save_to_csv(sorting_results, r'd:\桌面\算法设计实验\data\sorting_results.csv')
    save_to_json(sorting_results, r'd:\桌面\算法设计实验\data\sorting_results.json')
    print("\nSorting results saved.\n")
    
    print("=== Testing Knapsack Algorithms ===")
    knapsack_results = test_knapsack()
    save_to_csv(knapsack_results, r'd:\桌面\算法设计实验\data\knapsack_results.csv')
    save_to_json(knapsack_results, r'd:\桌面\算法设计实验\data\knapsack_results.json')
    print("\nKnapsack results saved.\n")
    
    print("All tests completed successfully!")

if __name__ == "__main__":
    main()