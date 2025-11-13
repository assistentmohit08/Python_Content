# 💡 What it does:

"""filter() selects elements from a list that satisfy a condition (function returns True).

🧠 Syntax:
filter(function, iterable)
"""




# 1 : even number 
n1 = [ 1 , 2 , 3 , 4 , 5]
even  = list(filter(lambda x : x % 2 == 0,n1))
print(even)




"""📘 Example 2 – Real-life Analogy:

Imagine a job filter on LinkedIn 💼 —
You have a list of jobs, and you filter only “Data Analyst” jobs.
That’s literally what filter() does."""