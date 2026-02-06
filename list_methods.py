a = [1, 2, 3]
a.append(7)
print(a)
a.append("Bob")
print(a)
a[1] = "Alice"
print(a)
# Extend is same as append but adds another list
a.extend(["James", "Bond"])
print(a)

#pop removes an item from position
a.pop(4) #bob goes out!
print(a)

#remove, removes