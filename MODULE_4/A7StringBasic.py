# 🧠 1. String Reversal
"""Reversing a string means flipping the order of its characters.
Example: "mohit" → "tihom"
String को reverse करने का मतलब होता है — पहले वाला आखिरी बन जाएगा, आखिरी वाला पहला।"""

def reverse_string(s):
    print("Original String is : ", s)
    reversed_str = s[::-1]
    print("Reversed String is : " , reversed_str)
    return reversed_str

reverse_string("mohit")





# 🔄 2. String Rotation
print("\n\n string rotation \n\n")
"""String rotation means shifting characters from one end to another.

Example:
"abcde" rotated left by 2 → "cdeab"
"abcde" rotated right by 2 → "deabc" """

def rotate_str(s , k ):
    k = k%len(s)
    left_rotate =  s[k:] + s[:k]
    right_rotate = s[-k:] + s[:-k]
    print(f"left rotate by {k} : {left_rotate} ")
    print(f"right rotate by {k} : {right_rotate} ")

rotate_str("abcde" , 2)






# 💎 3. Palindrome Check
"""A palindrome is a string that reads the same forwards and backwards.
Example: "level", "madam", "radar" """

print("\n\n Palindrome check \n\n")

def is_palindrome(s):
    if s == s[::-1]:
        print(f"{s} is a palindrome !")
    else:
        print(f"{s} is not a palindrome !")

is_palindrome("Mohit") 
is_palindrome("MoM") 