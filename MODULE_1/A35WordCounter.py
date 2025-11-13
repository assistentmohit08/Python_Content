# Mini Project 2: Word Counter
# A Word Counter program reads a sentence or paragraph (or even a file) and counts:
# Total words
# Total characters
# Total sentences or lines

# 2️⃣ Why we use it?

# 👉 Word counter is used in:
# Text editors (like MS Word, Google Docs)
# SEO tools (to count article words)
# Data preprocessing in NLP (Natural Language Processing)

def word_counter(text):
    words = text.split()
    num_words = len(words)
    num_chars = len(text)
    num_lines = text.count('\n') + 1
    return num_words, num_chars, num_lines

# Example usage
print("Word Counter program")
text = input("Entrer your text : \n")
# function call'
words , chars, lines = word_counter(text)
print(f"Total words: {words}")
print(f"Total characters: {chars}")
print(f"Total lines: {lines}")




# Try this Level-2 version: Read from a text file
# Word Counter from File

file_path = "example.txt"

with open(file_path, 'r') as file:
    text = file.read()

words, chars, lines = word_counter(text)

print("\nFile Analysis Complete ✅")
print("🔹 Word Count:", words)
print("🔹 Character Count:", chars)
print("🔹 Line Count:", lines)
