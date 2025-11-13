# 1️⃣ Linear Search (Brute Force)

"""Idea: Check every element one by one.
When to use: Small or unsorted arrays.
Time: O(n)
"""
print("\n\n linear Search \n\n")

def linear_search(arr , target ):
    for i in range (len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = [ 1 ,2  , 3  ,4   ,5 ]

print(linear_search(arr , 2))




# 2️⃣ Binary Search (Efficient)
"""
Idea: Only works on sorted arrays.
We divide the array into halves each time and discard one half.

Time: O(log n)

Key Intuition: Think of guessing a number between 1–100 — each guess halves the range!"""

print("\n\n Binary Search \n\n")

def binary_search(arr , target):
    low , high = 0 , len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else :
            high = mid - 1
    return -1

arr = [1 , 3 , 5 , 6 , 8 ,99]
print(binary_search(arr , 6))





