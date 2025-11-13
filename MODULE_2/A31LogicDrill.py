# What is an Iterator?

"""An iterator is an object that allows you to loop through elements one by one — but it remembers where it was in the sequence.

Iterator एक ऐसा object होता है जो data को एक-एक करके देता है, और हर बार याद रखता है कि पिछली बार कहाँ तक पहुँचा था।

Imagine you are reading a book 📖.
Each time you read one page, you put a bookmark at your current page number —
Next time you open it, you continue from exactly that point.

➡️ That bookmark is like an iterator — it remembers the position!
"""


# 

"""nums = [10, 20, 30]
it = iter(nums)   # convert list into iterator

print(next(it))  # Output: 10
print(next(it))  # Output: 20
print(next(it))  # Output: 30
"""





# What is a Generator?
"""A generator is a simpler way to create iterators using the yield keyword instead of return.

Generator iterator जैसा ही होता है, बस इसे बनाना आसान है — इसमें yield keyword का इस्तेमाल होता है।

Generator is like a water tap 🚰 —
You don’t pour all the water at once (like a list),
You just open the tap and get one drop at a time when needed.

💭 Efficient, saves memory, and gives output lazily.
"""

# 


"""def count_upto(n):
    i = 1
    while i <= n:
        yield i
        i += 1

for num in count_upto(5):
    print(num)
"""






# 1️⃣ What is a Decorator?
"""Decorator एक ऐसा function है जो किसी दूसरे function को input के रूप में लेता है, उसमें कुछ नया behavior जोड़ता है, और modified function वापस देता है।

💡 Real-life Analogy:

Imagine you baked a plain cake 🎂,
then you add chocolate syrup, nuts, and cream —
you didn’t change the cake’s base, you decorated it!

👉 That’s what decorators do in Python — they decorate functions with new abilities."""




# 
def decorator_func(original_func):
    def wrapper_func():
        print("Before Function run")
        original_func()
        print("after function runs")
    return wrapper_func

@decorator_func
def say_hello():
    print("Hello - Mohit")

say_hello()
"""
🔍 Step-by-Step Breakdown:

1️⃣ @decorator_func = applies the decorator to say_hello()
2️⃣ When we call say_hello(), actually wrapper_func() runs.
3️⃣ It first prints “Before…”, then calls the original function, then prints “After…”.

💬 Decorator ने function के चारों ओर “extra layer” जोड़ दी।"""