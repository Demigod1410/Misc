name="Daksh"
age=22
print (name)
print (age)
print (type(name))
print (type(age))

Course, year = 'MSc', 2027
print (Course, year)

num= int(input("Enter a number: "))
if num >= 0:
    print("The number is positive.")
else:
    print("The number is negative or zero.")

for i in range(1,11):
    print(i)


numbers = [1, 2, 3, 4, 5]
for num in numbers:
    print(num)

numbers = [1, 2, 3, 4, 10]
print("Sum of numbers:", sum(numbers))
print("Average of numbers:", sum(numbers)/len(numbers))
print("Maximum number:", max(numbers))

list1 = [1, 2, 3, 4, 5]
list2 = [6, 7, 8, 9, 10]
combined_list = list1 + list2
print("Combined list:", combined_list)

t=(1, 2, 3, 4, 5)
print("Tuple:", t)
print(t[1])

list1 = [1, 2, 3, 4, 5]
list1[2] = -10

a={1, 2, 3, 4, 5}
b={4, 5, 6, 7, 8}
print(a.union(b))
print (a.intersection(b))   

student={"name": "Alice", "age": 20, "grade": "A"}
print(student["name"])
print(student.get("age"))
print(student.keys())
print(student.values ())


def greet(name):
    return (f"Hello, {name}!")
print(greet("Rahul"))