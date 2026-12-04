# Empty dict
items = dict()
print(items,type(items))

# Non Empty dict
employe1 = {"name":"varun","role":"developer","skill":"python","age":22,"experience":0}
print(employe1,type(employe1),id(employe1))
print(employe1["name"])

# Bulit-in Methods in dict
emp_details = employe1.copy() # copy()
print(emp_details,type(emp_details),id(emp_details))  

#fromkeys()
students = ("s1","s2","s3","s4","s5")
marks = dict.fromkeys(students)
print(marks)
maths_marks =dict.fromkeys(students,75) # with value
print(maths_marks)

# get()
print(employe1.get("age"))

# items()
print(employe1.items())

#keys()
print(employe1.keys())

# values()
print(employe1.values())

# pop(key)
print(employe1.pop("age"))
print(employe1)

# popitem()
print(emp_details.popitem())
print(emp_details)

# setdefault()
print(emp_details.setdefault("age",25)) # if exists it ignore
print(emp_details)
# if not exists it inserts
print(emp_details.setdefault("loaction","hyd"))
print(emp_details)

# update()
print(emp_details.update({"experience":1}))
print(emp_details.update({"location":"bangalore"}))
print(emp_details)

# clear()
print(marks.clear())
print(marks,type(marks))