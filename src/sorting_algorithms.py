import random
import sys
import time

class SortingAlgorithms:
    def __init__(self):
        self.compare_count = 0
        self.subproblem_sizes = []
    
    def reset_counters(self):
        self.compare_count = 0
        self.subproblem_sizes = []
    
    def bubble_sort(self, arr):
        self.reset_counters()
        n = len(arr)
        for i in range(n):
            swapped = False
            for j in range(0, n-i-1):
                self.compare_count += 1
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr.copy()
    
    def merge_sort(self, arr):
        self.reset_counters()
        result = self._merge_sort_helper(arr)
        return result
    
    def _merge_sort_helper(self, arr):
        n = len(arr)
        self.subproblem_sizes.append(n)
        
        if n <= 1:
            return arr
        
        mid = n // 2
        left = self._merge_sort_helper(arr[:mid])
        right = self._merge_sort_helper(arr[mid:])
        
        return self._merge(left, right)
    
    def _merge(self, left, right):
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            self.compare_count += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    def quick_sort(self, arr):
        self.reset_counters()
        result = arr.copy()
        self._quick_sort_helper(result, 0, len(result) - 1)
        return result
    
    def _quick_sort_helper(self, arr, low, high):
        if low < high:
            size = high - low + 1
            self.subproblem_sizes.append(size)
            
            pivot_idx = self._partition(arr, low, high)
            self._quick_sort_helper(arr, low, pivot_idx - 1)
            self._quick_sort_helper(arr, pivot_idx + 1, high)
    
    def _partition(self, arr, low, high):
        pivot = arr[high]
        i = low - 1
        
        for j in range(low, high):
            self.compare_count += 1
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

def generate_random_data(size):
    return [random.randint(1, 100000) for _ in range(size)]

def test_sorting_algorithms():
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
        merge_subproblems = sorted(set(sorter.subproblem_sizes))
        
        quick_data = data.copy()
        start_time = time.time()
        sorter.quick_sort(quick_data)
        quick_time = (time.time() - start_time) * 1000
        quick_compares = sorter.compare_count
        quick_subproblems = sorted(set(sorter.subproblem_sizes))
        
        results.append({
            'size': size,
            'bubble_time': bubble_time,
            'bubble_compares': bubble_compares,
            'merge_time': merge_time,
            'merge_compares': merge_compares,
            'merge_subproblems': merge_subproblems,
            'quick_time': quick_time,
            'quick_compares': quick_compares,
            'quick_subproblems': quick_subproblems
        })
        
        print(f"Size {size}: Bubble={bubble_time:.2f}ms({bubble_compares} compares), "
              f"Merge={merge_time:.2f}ms({merge_compares} compares), "
              f"Quick={quick_time:.2f}ms({quick_compares} compares)")
    
    return results

if __name__ == "__main__":
    test_sorting_algorithms()