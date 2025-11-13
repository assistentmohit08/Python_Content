# 🔹 1. What is NumPy?
"""NumPy (Numerical Python) is a library for fast mathematical computation.

It allows you to work with arrays, matrices, and perform vectorized operations much faster than traditional Python lists."""

import numpy as np
# 🔹 2. Why NumPy Is So Important

"""Foundation of Pandas, Scikit-learn, TensorFlow, PyTorch
✅ Used for Data Cleaning, Machine Learning, and Mathematical Analysis
✅ Handles millions of numbers efficiently

📊 Example use-cases:
Storing sensor data
Performing matrix operations in ML
Statistical or scientific computation"""


# 🔹 3. Installing and Importing NumPy

"""You can install NumPy with:

pip install numpy

then import it 

import numpy as np"""




# 4. Creating NumPy Arrays
"""import numpy as np

arr = np.array([10 , 20 , 30 , 40000])
print(arr)
print(type(arr))"""




# 5. Difference Between List and NumPy Array
"""
| Feature    | Python List        | NumPy Array                      |
| ---------- | ------------------ | -------------------------------- |
| Speed      | Slow               | Very Fast                        |
| Type       | Can mix (int, str) | Same data type only              |
| Memory     | More               | Less                             |
| Operations | Manual loops       | Vectorized (whole array at once) |
"""




# 🔹 6. Creating Arrays in Different Ways

"""import numpy as np

a = np.zeros(5)           # 5 zeros
b = np.ones(4)            # 4 ones
c = np.arange(1, 10, 2)   # range with step
d = np.linspace(1, 5, 5)  # equally spaced
e = np.random.randint(1, 100, 5)  # random numbers

print(a)
print(b)
print(c)
print(d)
print(e)
"""




# 7. Array Shape and Dimensions
"""import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)
print(arr.ndim)
print(arr.size)
"""
"""💬 Explanation:

shape: rows × columns
ndim: number of dimensions
size: total elements"""




# 🔹 8. Array Indexing and Slicing
"""arr = np.array([10, 20, 30, 40, 50])
print(arr[0])      # first element
print(arr[-1])     # last element
print(arr[1:4])    # slicing"""





# 🔹 9. Vectorized Operations (Main Power ⚡)
"""a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print(a + b)
print(a * b)
print(a ** 2)
"""
# यहाँ कोई loop नहीं लिखा गया —
# NumPy पूरे array पर एक साथ operation करता है (Vectorization).




# 🔹 10. Useful Array Methods
"""arr = np.array([10, 20, 30, 40, 50])

print(arr.sum())       # total
print(arr.mean())      # average
print(arr.min())       # smallest
print(arr.max())       # largest
print(arr.std())       # standard deviation
"""




# 🔹 11. Reshaping Arrays
"""arr = np.arange(1, 10)
reshaped = arr.reshape(3, 3)
print(reshaped)
"""


# task 
marks = np.array([80,75,90,85,70])
print("total marks ",marks.sum())
print("Average marks: ",marks.mean())
print("highest marks is :",marks.max())
print("Lowest marks is : ",marks.min())

print(marks + 5)