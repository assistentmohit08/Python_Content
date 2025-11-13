# Question 1️⃣ → Remove duplicates from a list using set

nums = [10, 20, 10, 30, 20]
unique_nums = list(set(nums))
print("Original List:", nums)
print("List after removing duplicates:", unique_nums)




# Question 2️⃣ → Find common elements between two lists using set intersection

List1 = {1, 2, 3, 4}
List2 = {3, 4, 5, 6}
print(List1 & List2)
print(set(List1).intersection(set(List2)))





# Question 3️⃣ → Check whether two sets are disjoint
# Two sets are disjoint if they have no common elements.

setA = {1, 4,2, 3}
setB = {4, 5, 6}
if setA.isdisjoint(setB):
    print("Sets are disjoint")
else:
    print("not disajoint")





# Question 4️⃣ → Perform union and difference on given sets

A = {1, 2, 3}
B = {3, 4, 5}

print("Union:", A.union(B))
print("A - B:", A.difference(B))
print("B - A:", B.difference(A))
