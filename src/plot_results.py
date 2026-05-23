import json
import os
import sys

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
except ImportError:
    print("Matplotlib not installed. Please install it with 'pip install matplotlib'")
    sys.exit(1)

def plot_sorting_results():
    with open(r'd:\桌面\算法设计实验\data\sorting_results.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    sizes = [item['size'] for item in data]
    
    bubble_time = [item['bubble_time_ms'] for item in data]
    merge_time = [item['merge_time_ms'] for item in data]
    quick_time = [item['quick_time_ms'] for item in data]
    
    bubble_compares = [item['bubble_compares'] for item in data]
    merge_compares = [item['merge_compares'] for item in data]
    quick_compares = [item['quick_compares'] for item in data]
    
    plt.figure(figsize=(12, 6))
    plt.plot(sizes, bubble_time, label='Bubble Sort', marker='o')
    plt.plot(sizes, merge_time, label='Merge Sort', marker='s')
    plt.plot(sizes, quick_time, label='Quick Sort', marker='^')
    plt.xlabel('Input Size')
    plt.ylabel('Execution Time (ms)')
    plt.title('Sorting Algorithm Execution Time Comparison')
    plt.legend()
    plt.grid(True)
    plt.savefig(r'd:\桌面\算法设计实验\results\sorting_time.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    plt.figure(figsize=(12, 6))
    plt.plot(sizes, bubble_compares, label='Bubble Sort', marker='o')
    plt.plot(sizes, merge_compares, label='Merge Sort', marker='s')
    plt.plot(sizes, quick_compares, label='Quick Sort', marker='^')
    plt.xlabel('Input Size')
    plt.ylabel('Comparison Count')
    plt.title('Sorting Algorithm Comparison Count')
    plt.legend()
    plt.grid(True)
    plt.savefig(r'd:\桌面\算法设计实验\results\sorting_comparisons.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("Sorting plots saved.")

def plot_knapsack_results():
    with open(r'd:\桌面\算法设计实验\data\knapsack_results.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    capacities = sorted(set(item['capacity'] for item in data))
    
    for capacity in capacities:
        capacity_data = [item for item in data if item['capacity'] == capacity]
        sizes = [item['size'] for item in capacity_data]
        
        dp_time = [item['dp_time_ms'] for item in capacity_data]
        greedy_time = [item['greedy_time_ms'] for item in capacity_data]
        
        plt.figure(figsize=(12, 6))
        plt.plot(sizes, dp_time, label='Dynamic Programming', marker='o')
        plt.plot(sizes, greedy_time, label='Greedy', marker='s')
        plt.xlabel('Number of Items')
        plt.ylabel('Execution Time (ms)')
        plt.title(f'Knapsack Algorithm Execution Time Comparison (Capacity={capacity})')
        plt.legend()
        plt.grid(True)
        plt.savefig(rf'd:\桌面\算法设计实验\results\knapsack_time_{capacity}.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    print("Knapsack plots saved.")

def main():
    plot_sorting_results()
    plot_knapsack_results()
    print("All plots generated successfully!")

if __name__ == "__main__":
    main()