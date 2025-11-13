str1 = "radhe "
str2 = "krishna"
str3 = str1 + str2

# accessing characters
print(str1[0])
print(str2[3])

# slicing 
print(str3[0:7])

# length of string
print(len(str3))

# concatination
print(str1 + str2)

# | Line | Code                | Explanation (English + Hindi)                          |
# | ---- | ------------------- | ------------------------------------------------------ |
# | 1    | `str1 = "Hello"`    | Creates a string with text “Hello” → एक string बनाई गई |
# | 2    | `str1[0]`           | Access first character “H” → पहला अक्षर                |
# | 3    | `str3[0:7]`         | Takes characters from index 0 to 6 → `"Welcome"`       |
# | 4    | `len(str1)`         | Counts total characters → “Hello” में 5 letters        |
# | 5    | `str1 + " " + str2` | Concatenates (joins) both → `"Hello Python"`           |


# ✅ Summary (Recap):
# | English                                                 | Hindi                                                               |
# | ------------------------------------------------------- | ------------------------------------------------------------------- |
# | Strings are sequences of characters used for text data. | String characters की sequence होती है जो text को represent करती है। |
# | Indexing starts from 0.                                 | Index 0 से शुरू होता है।                                            |
# | Strings are immutable (we’ll learn this next).          | String बदले नहीं जा सकते — ये हम अगले part में सीखेंगे।             |



# Example string
text = "PYTHON"

# Indexing (accessing single characters)
print(text[0])    # P
print(text[3])    # H
print(text[-1])   # N  (negative indexing → from end)

# Slicing (getting substring)
print(text[0:4])  # PYTH
print(text[2:])   # THON (from index 2 to end)
print(text[:3])   # PYT  (from start to index 2)
print(text[-3:])  # HON  (last 3 letters)
print(text[::-1]) # NOHTYP (reverse string)


# Indexing → Accessing individual characters of a string using their position (index).

# Slicing → Extracting a portion (substring) of a string using index range.