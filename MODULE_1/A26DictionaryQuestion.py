# Question 1️⃣: Create a dictionary to store employee info and print all keys and values.
# A dictionary stores data in key-value pairs — similar to a real-world dictionary (word → meaning).
# To access information quickly using keys instead of indexes.

employee = {
    "name": "Mohit",
    "age": 22,
    "dept": "Data Science",
    "salary": 50000
}

# print("All Keys:", employee.keys())
# print("All Values:", employee.values())




# Question 2️⃣: Count the frequency of words in a sentence using a dictionary.
# use dictionary to map each word → its count.

sentence = "python is fun and python is powerful"
sentence2 = "datascience"
freq = {}
words = sentence.split()
for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1
print("Word Frequency:", freq)

freq2 ={}
for word in sentence2:
    if word in freq2:
        freq2[word] += 1
    else:
        freq2[word] = 1
print("Character Frequency:", freq2)





# Question 3️⃣: Merge two dictionaries without using update()
# You can combine two dictionaries using unpacking (**) or loops.
# To combine multiple data sources.


dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}

merged = {**dict1, **dict2}
print("Merged Dictionary:", merged)





# Question 5️⃣: Convert two lists into a dictionary using zip().
# zip() pairs elements from multiple iterables.
# To combine related data (like names and marks)


keys = ['A', 'B', 'C']
values = [85, 90, 95]

student_dict = dict(zip(keys, values))
print("Dictionary from lists:", student_dict)
