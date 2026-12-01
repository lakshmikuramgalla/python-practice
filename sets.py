# Empty set 
s = set()
print(type(s),s)

# Non Empty set 
s1 = {"python",10,56,35,True,10}
print(s1,type(s1))

l = [1,2,3,4,5,5,4,3]
print(l,type(l))
s2 = set(l)
print(s2,type(s2))

t = (1,"java",False,55,54,59,75,69,55,59)
print(t,type(t))
s3 = set(t)
print(s3,type(s3))

# tuple in set
skills = {"apple","banana",("mango","orange"),"guva"}
print(skills,type(skills))