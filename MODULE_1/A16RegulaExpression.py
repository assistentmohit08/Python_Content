import re
text = "Contact me at mohit123@gmail.com or call 9876543210"

# search for first email
pattern_email = r'\S+@\S+'
email = re.search(pattern_email, text)
print("First email found:", email.group())


# find all the number 
number = re.findall(r'\d+' , text)
print("All numbers found:", number)


# replace digit with *
masked = re.sub(r'\d' , '*' , text)
print("Masked text:", masked)


# split text by space 
words = re.split(r'\s',text)
print(words)


# | Line | Code                          | Output                                              | Explanation (English + Hindi)                                     |
# | ---- | ----------------------------- | --------------------------------------------------- | ----------------------------------------------------------------- |
# | 1    | `re.search(r'\S+@\S+', text)` | [mohit123@gmail.com](mailto:mohit123@gmail.com)     | Finds first substring that looks like email → पहला email find हुआ |
# | 2    | `re.findall(r'\d+', text)`    | ['123', '9876543210']                               | Finds all digit sequences → सभी numbers find हुए                  |
# | 3    | `re.sub(r'\d', '*', text)`    | Contact me at mohit***@gmail.com or call ********** | Replaces all digits with * → mask किया                            |
# | 4    | `re.split(r'\s', text)`       | list of words                                       | Splits text into words at spaces → text word-wise split           |
