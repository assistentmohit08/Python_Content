# 💡 What it does:

"""reduce() repeatedly applies a function to the elements of an iterable — reducing them to a single value.
reduce() किसी list को बार-बार combine करके एक single value में बदल देता है।"""

# ⚙️ You must import it first:
from functools import reduce



# 1 : sum of all numbers 
from functools import reduce

n2 = [1 , 2 , 3 , 4 , 5]
total = reduce(lambda x , y : x + y,n2)
print(total)


# Quick Comparison Table
"""| Function   | Purpose                   | Output                           |
| ---------- | ------------------------- | -------------------------------- |
| `map()`    | Transform each element    | New list with same size          |
| `filter()` | Select based on condition | New list (smaller or equal size) |
| `reduce()` | Combine all into one      | Single value                     |
"""