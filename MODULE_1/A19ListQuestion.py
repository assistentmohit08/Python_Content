# 1️⃣ Find the Second Largest Number in a List

# We need to find the second biggest number from all numbers in a list.
# It helps in ranking problems — like finding the 2nd highest score, 2nd largest sale, etc.
# Many coding rounds check this to test loop logic and comparison understanding.

# We will maintain two variables:
# largest → keeps track of highest value
# second_largest → keeps track of 2nd highest value

# We loop through the list, updating both when a new bigger number is found.


numbers = [10, 34, 67,  45]
Largest = secondL = float('-inf') # Initialize to smallest possible value
for num in numbers:
    if num > Largest:
        secondL = Largest
        Largest = num
    elif num > secondL and num != Largest:
        secondL = num
print("Second Largest Number is:", secondL)


# second smallest 
Smallest = secondS = float('inf') # Initialize to largest possible value
for num in numbers:
    if num < Smallest:
        secondS = Smallest
        Smallest = num
    elif num < secondS and num != Smallest:
        secondS = num
print("Second Smallest Number is:", secondS)




# 🧠 2️⃣ Reverse a List without using reverse() or slicing
# We need to flip the list — last element becomes first.
# Used in many real-world operations like reversing data order, undo stacks, etc.
# Tests your loop understanding and index logic

# 🔹 Intuition
# Use two pointers —
# start at 0
# end at len(list)-1
# Swap elements until they meet.

arr = [1, 2, 3, 4, 5]
start = 0
end = len(arr) - 1
while start < end :
    arr[start] , arr[end] = arr[end] , arr[start]
    start += 1
    end -= 1
print("Reversed List is:", arr)





# 🧠 3️⃣ Remove All Duplicates from a List
# If a number repeats, we keep it only once.
# To get unique data — useful in data cleaning, analytics, etc.
# Use a set because sets automatically remove duplicates.
data = [1, 2, 2, 3, 4, 4, 5]
uniqueData = list(set(data))
print("List after removing duplicates:", uniqueData)





# 🧠 4️⃣ Find the Sum of Even Numbers in a List
# Even numbers → divisible by 2 (n % 2 == 0)
# Basic loop + condition checking test.
# Loop through each number, add it only if even.

numbers = [1, 2, 3, 4, 5, 6]
evenSum = 0
for num in numbers:
    if num % 2 == 0:
        evenSum += num
print("Sum of Even Numbers is:", evenSum)






# 🧠 5️⃣ Merge Two Lists Without Using +
# We want to combine two lists.
# Common in merging data or arrays.
# Use a loop to append all elements of second list into first.

l1 = [1 ,2 , 3]
l2 = [4 , 5 , 6]
for i in l2:
    l1.append(i)
print("Merged List is:", l1)







# 🧠 6️⃣ Input 5 Numbers and Print Average

n = int(input("Enter a number : "))
nums = []
for i in range(n):
    num = int(input("enter number: "))
    nums.append(num)

avg = sum(nums)/n
print("Average is:", avg)






# 🧠 7️⃣ Check if a List is Palindrome
# A list is palindrome if it reads same forward and backward.
# Example → [1, 2, 3, 2, 1]
# Used in pattern and string-related interview questions.
# Compare first element with last, second with second-last, etc.
# If all match → palindrome.

arr = [1 , 2 , 3  , 1]
isPalindrome = True
start = 0
end = len(arr) - 1
while start < end:
    if arr[start] != arr[end]:
        isPalindrome = False
        break
    start += 1
    end  -= 1
print("Palindrome " if isPalindrome else "Not a Palindrome ")