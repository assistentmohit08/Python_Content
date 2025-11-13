# — Sorting Algorithms

# 1️⃣ Bubble Sort (Simple but Slow)

"""Idea: Compare adjacent elements and swap if in wrong order.

Time: O(n²)
Good for: Understanding sorting logic step-by-step."""

print("\n\n Bubble sort  \n\n")

def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        for j in range (n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j] , arr[j + 1] = arr[j + 1],arr[j]
    return arr

print(bubble_sort([3 , 2 , 5 , 6 , 2, 1]))





# 2️⃣ Selection Sort

"""Idea: Select the minimum element from unsorted part and put it at correct position.

Time: O(n²)"""

print("\n\n Selection  sort  \n\n")


def selection_sort(arr):
    n = len(arr)
    for i in range (n):
        min_index = i
        for j in range(i+1 , n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i] , arr[min_index] = arr[min_index] , arr[i]
    return arr

print(selection_sort([5 ,2 , 3 ,1 ,0]))





# 3️⃣ Insertion Sort
"""
Idea: Build the sorted list one element at a time, inserting new elements in their correct place.

Time: O(n²), best O(n)"""
print("\n\n Insertion  sort  \n\n")

def insertion_sort(arr):
    for i in range (1 , len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j-=1
        arr[j+1]=key
    return arr

print("sorted array is : ", insertion_sort([2 , 4 , 3 , 1, 2, 0]))