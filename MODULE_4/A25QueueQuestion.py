# 💭 Problem
"""
Given an array arr and window size k, find the first negative integer in every window of size k.
If no negative exists, put 0.

Example
Input: arr = [12, -1, -7, 8, -15, 30, 16, 28], k = 3
Output: [-1, -1, -7, -15, -15, 0]"""

# 🎯 Intuition


"""We use a queue (deque) to store indices of negative elements.

👉 For each index i:

Add its index to queue if it’s negative.

Remove from queue if it’s outside the window (i - k).

Once we reach window size k, the first element in queue = first negative.

If queue empty → add 0."""



from collections import deque

def first_negative_in_window(arr , k ):
    q = deque()
    res = []

    for i in range(len(arr)):
        if arr[i] < 0:
            q.append(i)
        
        # remove indices out of current windows 
        while q and q[0] <= i-k:
            q.popleft()
        
        # add result once first winfow completed 
        if i >= k-1:
            res.append(arr[q[0]] if q else 0)
    return res 

# Example
arr = [12, -1, -7, 8, -15, 30, 16, 28]
print(first_negative_in_window(arr, 3))