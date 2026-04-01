from search_algorithms import recursive_binary_search, iterative_binary_search,sequential_search
import random

arr = [random.randint(1, 100) for _ in range(20)]
arr = sorted(arr)
target = random.choice(arr) if random.random() < 0.5 else 999

#Recursive Binary
index = recursive_binary_search(arr, target, 0, len(arr) - 1)
print(f"Recursive Binary Search: {target} found at index {index}" if index != -1 
      else f"Recursive Binary Search: {target} not found")

#Iterative Binary
index = iterative_binary_search(arr, target)
print(f"Iterative Binary Search: {target} found at index {index}" if index != -1 
      else f"Iterative Binary Search: {target} not found")

#sequential
index = sequential_search(arr, target)
print(f"Sequential Search: {target} found at index {index}" if index != -1 
      else f"Sequential Search: {target} not found")

