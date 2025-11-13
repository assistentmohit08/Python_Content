# What are Iterators?
"""
An iterator is an object that can be iterated (looped) over, like in a for loop. It returns one element at a time when you call next() on it.
    
Iterator वो object होता है जिससे हम एक-एक item को निकाल सकते हैं, जैसे हम loop में करते हैं।
हर बार जब हम next() लगाते हैं, ये अगला element देता है।"""

numbers = [1, 2, 3]
it = iter(numbers)

print(next(it))  # 1
print(next(it))  # 2
print(next(it))  # 3





# : What are Generators?
"""A generator is a special kind of iterator that is easier to write — it automatically handles __iter__() and __next__() for you using the yield keyword.


Generator एक आसान तरीका है iterator बनाने का — इसमें हमें yield keyword का इस्तेमाल करना होता है, और Python बाकी सब अपने-आप संभाल लेता है।"""

print("\n Generator \n")
def simple_gen():
    yield 1
    yield 2
    yield 3

for x in simple_gen():
    print(x)
