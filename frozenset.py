# Frozenset()
s1 = {"java","python","js"}
s2 = {"js","html","css"}
fs1 = frozenset(s1)
fs2 = frozenset(s2)
print(s1,s2)
print(type(s1),type(s2))
print(fs1,fs2)
print(type(fs1),type(fs2))

# Built-in methods
print(fs1.difference(fs2))
print(fs1.intersection(fs2))
print(fs1.isdisjoint(fs2))
print(fs1.issubset(fs2))
print(fs1.issuperset(fs2))
print(fs1.symmetric_difference(fs2))
print(fs1.union(fs2))