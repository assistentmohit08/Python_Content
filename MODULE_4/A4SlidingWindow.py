"""Efficiently handle problems involving subarrays or substrings of contiguous elements.

Sliding Window का मतलब है — जब हमें किसी array या string के लगातार elements का हिस्सा (window) analyze करना होता है, और हमें उसे बार-बार move (slide) करना होता है ताकि पूरा array efficiently check कर सकें।"""




# ⚙️ Real-Life Example:
"""Suppose you want to find:

“Maximum sum of 3 consecutive days’ temperatures.”

Instead of summing each 3-day group again and again,
you slide your 3-day window → remove the leftmost day, add the next day.

That’s Sliding Window."""




# 🧩 What is Sliding Window?

"""👉 It is a technique to reduce nested loops (O(n²)) into single loop (O(n))
by maintaining a range (window) over the array or string.

We expand or shrink the window as per the condition."""




# 🔹 There are two types:

"""Fixed-size window → when window length is known (like k = 3)

Variable-size window → when window expands or shrinks dynamically"""




# 🧮 2. Example 1 — Fixed Size Window

# Problem: Find the maximum sum of subarray of size k

arr = [2 ,1 , 5 , 1 , 3 , 2]
k = 3

def max_sum_subarray(arr , k):
    window_sum = sum(arr[:k])
    max_sum = window_sum

    for i in range(k , len(arr)):
        window_sum += arr[i] - arr[i-k]
        max_sum = max(max_sum , window_sum)
    return max_sum

print("Max Subarray is : ", max_sum_subarray(arr , k ))





# 🧩 3. Example 2 — Variable Size Window

# Problem: Longest Subarray with Sum ≤ K

# 👉 Window size not fixed; we grow or shrink it as per condition.

"""
tracing out :-

arr = 2 1 1 1 3 2 1 

2 1 1 1 
1 1 1 3
1 1 3
1 3 2 
3 2 
2 1 

so from all this the max length is 3
"""


print("\n\n New Questioon \n\n")


def longest_subarray_sum_k(arr, k):
    left = 0
    current_sum = 0
    max_len = 0
    
    for right in range(len(arr)):
        current_sum += arr[right]
        
        # shrink window till sum <= k
        while current_sum > k:
            current_sum -= arr[left]
            left += 1
        
        max_len = max(max_len, right - left + 1)
    
    return max_len

print(longest_subarray_sum_k([2,1,1,1,3,2,1], 5))






# 🧩 4. Example 3 — Sliding Window on Strings

print("\n\n New Questioon \n\n")

"""Problem: Longest substring without repeating characters
Example Input: "abcabcbb"

Logic:
Use window and a set to store current characters.
If duplicate appears → shrink window from left.
Keep track of max length."""



def longest_unique_substring(s):
    seen = set()
    left = 0 
    max_len = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_len = max(max_len , right - left + 1)
    return max_len

print("Longest substring unique is : " , longest_unique_substring("abbcd"))




# 🧮 Summary Table
"""| Type          | Example                          | Time | Space |
| ------------- | -------------------------------- | ---- | ----- |
| Fixed-size    | Max sum subarray                 | O(n) | O(1)  |
| Variable-size | Longest sum ≤ k                  | O(n) | O(1)  |
| String        | Longest substring without repeat | O(n) | O(n)  |
"""

print("\n\n New Questioon \n\n")