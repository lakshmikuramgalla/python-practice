# add()
s = {1,2,5,7,9,15,27,89,92}
s.add(59)
print(s,type(s))
s.add((25,45,35))
print(s,type(s))

# copy()
s1 = s.copy()
print(s1,type(s1))
print(id(s),id(s1))

# clear()
s1.clear()
print(s1)

#difference()
s1_skills = {"java","python","sql"}
s2_skills = {"sql","html","js"}
print(s1_skills.difference(s2_skills)) # s1-s2
print(s2_skills.difference(s1_skills)) # s2-s1
print(s1_skills,s2_skills)

# difference_update()
print(s1_skills.difference_update(s2_skills))
print(s1_skills,s2_skills)

# remove()
s.remove(27)
print(s)

# discard()
s1_skills.discard("sql")
print(s1_skills)

#intersection()
m1 = {25,35,45,65}
m2 = {25,39,59,70}
print(m1.intersection(m2))

# intersection_update()
print(m2.intersection_update(m1))
print(m1,m2)

# isdisjoint()
print(m1.isdisjoint(m2))
marks1 = {25,65}
marks2 = {15,10}
print(marks1.isdisjoint(marks2))

# issubset()
even = {2,4,6,8,10,12,14,16}
two_muls = {2,4,6,8}
print(even.issubset(two_muls))
print(two_muls.issubset(even))

# issuperset()
print(even.issuperset(two_muls))
print(two_muls.issuperset(even))

# pop()
even.pop()
print(even)

# symmetric_difference()
f1 = {"apple","orange","mango"}
f2 = {"mango","guva","sapota"}
print(f1.symmetric_difference(f2))

# symmetric_difference_update()
print(f1.symmetric_difference_update(f2))
print(f1,f2)

# union()
print(f1.union(f2))

# update()
print(f1.update(f2))
print(f1,f2)