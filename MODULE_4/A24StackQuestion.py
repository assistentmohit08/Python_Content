# 🧩 Problem 1: Next Greater Element (NGE)

"""Q: Given an array, for each element find the next greater element to its right.
If no greater element exists, return -1.

Example
Input:  [4, 5, 2, 10, 8]
Output: [5, 10, 10, -1, -1]
"""

# 🎯 Intuition (Step-by-Step)

"""We need to find, for each element, the first greater number on its right.
Brute force = nested loop → O(n²), very slow.
We can use a stack to keep track of “potential” greater elements.
Traverse from right to left:
Pop smaller elements (they can’t be next greater for anyone).
If stack empty → no greater → -1
Else → stack.top() is next greater
Push current element into stack."""

def nexxt_greater_element(arr):
    n = len(arr)
    stack = []
    res = [-1] * n

    for i in range(n-1 , -1 , -1):
        while stack and stack[-1] <= arr[i]:
            stack.pop()
        if stack:
            res[i]=stack[-1]
        stack.append(arr[i])
    return res

arr = [4 , 5 , 2 , 10 , 8]
print(nexxt_greater_element(arr))