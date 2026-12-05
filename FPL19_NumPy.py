import numpy as np

n = int(input())
numbers = list(map(int, input().split()))

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print(f"Mean: {np.mean(arr):.2f}")

print("Elements at odd indices:", arr[1::2])

result = arr + 5

print("After adding 5:", result)