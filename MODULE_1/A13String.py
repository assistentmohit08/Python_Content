# Take a string " data Science " → strip it, convert to uppercase, and count letters 'S'.

str = " data Science "

print(str.strip())
print(str.strip().upper())
print(str.count("S"))


# Replace "Python" with "Java" in "I love Python Programming".
text = "I love Python Programming"
text2 = text.replace("Python" , "Java")
print(text2)


# Check if "12345" is numeric.
print("check this is number or not \n","12345".isdigit())



# Convert "hello world" to title case.
print("hello world".title())


# plit "Machine Learning with Python" into a list of words and join with "-"
sentence = "Machine Learning with Python"
word = sentence.split()
joined_sentence = "-".join(word)
print(joined_sentence)
