# 1️⃣ Rotate Array (Left / Right)

"""🎯 Problem

Given an array, rotate it by k positions either to the left or right."""

def rotate_array(arr, k, direction='left'):
    n = len(arr)
    k %= n  # handle if k > n

    if direction == 'left':
        rotated = arr[k:] + arr[:k]
    else:
        rotated = arr[-k:] + arr[:-k]
    
    print(f"Rotated {direction} by {k}: {rotated}")
    return rotated

rotate_array([1, 2, 3, 4, 5], 2, 'left')
rotate_array([1, 2, 3, 4, 5], 2, 'right')






# 🪞 2️⃣ Reverse Words in a Sentence
"""🎯 Problem

Given a string (sentence), reverse the order of words, but keep the words themselves intact.

🧠 Intuition 
We’re not reversing letters, only word positions.
To do this:

Split the sentence into a list of words.

Reverse the list.

Join them back into a string.

That’s it — 3-step logic.
"""

def reverse_word(sentence):
    # 1: split the sentence into word 
    words = sentence.split()

    # 2 : reverse the list of word 
    reversed_word = words[::-1]

    # join them back 
    reversed_string = ' '.join(reversed_word)

    print(f"original : {sentence}")
    print(f"reversed : {reversed_string}")
    return reversed_string

reverse_word("i love data science ")