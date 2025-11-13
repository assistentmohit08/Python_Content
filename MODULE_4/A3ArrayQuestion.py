# Prefix Sum

"""To quickly calculate sum of elements between two indexes (i and j) in O(1) time
instead of looping every time."""

# def prefix_sum(arr):
#     prefix = [0]*len(arr)
#     prefix[0] = arr[0]

#     for i in range(1 , len(arr)):
#         prefix[i] = prefix[i-1] + arr[i]
    
#     return prefix

# arr = [1 , 2  , 3 , 4 , 5]
# prefix = prefix_sum(arr)
# print("Prefix array is :- ", prefix)

# # range sum query :- 
# l , r = 1 , 3
# if l == 0:
#     print("Sum = ", prefix[r])
# else:
#     print("sum = ",prefix[r] - prefix[l-1])





# Kadane’s Algorithm

"""Find the maximum subarray 
किसी array के अंदर वो continuous subarray ढूँढो जिसका sum सबसे ज़्यादा हो।"""

# def kadane(arr):
#     curr_sum = 0
#     max_sum = arr[0]
    
#     for i in range(len(arr)):
#         curr_sum += arr[i]
#         if curr_sum > max_sum:
#             max_sum = curr_sum
#         if curr_sum < 0:
#             curr_sum = 0
#     return max_sum

# arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# print("Maximum Subarray Sum =", kadane(arr))





# Sliding Window Technique
"""जहाँ हम एक फिक्स या बदलती हुई window से problems solve करते हैं
🧩 Why We Need Sliding Window?

Sometimes, we need to process a subset (window) of elements continuously — like:
Find the maximum sum of a subarray of size k
Find the longest substring without repeating characters
Count number of subarrays satisfying some condition
Using loops for each subarray → O(n²). ❌
Using Sliding Window → O(n). ✅

कई बार हमें array या string में एक छोटे हिस्से (window) पर काम करना होता है।
अगर हर बार नया loop चलाएँगे तो time बहुत बढ़ेगा।
इसलिए हम window को slide करते हैं ताकि हर बार सिर्फ नया आने और पुराना जाने वाला element ही handle करें।

💡 Sliding Window Idea:

Instead of recomputing the sum every time,
we slide the window by 1 step and:
Subtract the element leaving the window
Add the new element entering the window
So, total time → O(n)
"""



def max_sum_subarray(arr , k):
    # sum of first k element 
    curr_sum = sum(arr[:k])
    max_sum = curr_sum

    print(f"initial window : {arr[:k]} , sum = {curr_sum}")

    # slide the window 
    for i in range (k , len(arr)):
        # substract element that moves out and add the new one 
        outgoing = arr[i-k]
        incoming = arr[i]
        curr_sum = curr_sum - outgoing + incoming

        # print each step for clearity 
        print(f"Slide window moves : remove {outgoing} , add {incoming} -> new sum = {curr_sum}")

        # update max if needed 
        if curr_sum > max_sum:
            max_sum = curr_sum
    return max_sum

arr = [1,2,3,4,5,6]
k = 3
print("Maximum sum of subarray of size ", k , "is ",max_sum_subarray(arr , k))






print("\n\n new question \n\n")
# 🎯 Problem:

"""We are given an array containing n numbers in the range 1 to n+1, but one number is missing.
We need to find that missing number."""


def find_missing_num(arr):
    # length of array
    n = len(arr)

    # calculate expected sum from 1 to n +1
    expected_sum = (n + 1) * (n + 2) // 2

    # calculate actual sum 
    actual_sum = sum(arr)

    # missing number 
    missing_num = expected_sum - actual_sum

    return missing_num

arr = [ 1 , 2 , 3 , 5]
print("Missing number is : " , find_missing_num(arr))






print("\n\n new question \n\n")






