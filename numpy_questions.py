import numpy as np

# 7. Create a 3x3 identity matrix
identity_matrix = np.eye(3)

print("7. 3x3 Identity Matrix:")
print(identity_matrix)
print("Shape:", identity_matrix.shape)

# 8. Create a 3x4 array and iterate over it
array_3x4 = np.arange(1, 13).reshape(3, 4)

print("\n8. 3x4 Array:")
print(array_3x4)
print("Shape:", array_3x4.shape)

print("\nIterating over the array row by row:")
for row in array_3x4:
    print(row)

print("\nIterating over each element:")
for row in array_3x4:
    for element in row:
        print(element, end=" ")
    print()


import numpy as np

# List of numeric values
numbers_list = [10, 15, 12, 20, 25]

# Convert the list into a one-dimensional NumPy array
numbers_array = np.array(numbers_list)

print("Original List:", numbers_list)
print("NumPy Array:", numbers_array)
print("Dimensions:", numbers_array.ndim)
print("Shape:", numbers_array.shape)
print("Data Type:", numbers_array.dtype)

Arr1=np.array([[1, 2, 3], [4, 5, 6]])
print (Arr1)
print (Arr1.shape)
print ('sum column', Arr1.sum(axis=0))
print ('sum row', Arr1.sum(axis=1))
print ('sum array', Arr1.sum())
print ('Average column', Arr1.mean(axis=0))
print ('Average row', Arr1.mean(axis=1))
print ('Average array', Arr1.mean())
print ('Max column', Arr1.max(axis=0))
print ('Max row', Arr1.max(axis=1))
print ('Max array', Arr1.max())
print ('Min column', Arr1.min(axis=0))
print ('Min row', Arr1.min(axis=1))
print ('Min array', Arr1.min())

# Create a 2x3 array of random numbers from 10 to 50
# Upper bound 51 is exclusive, so numbers are in the range 10 to 50 inclusive
random_array = np.random.randint(10, 51, size=(2, 3))

print("\n2x3 Array of Random Numbers (10 to 50):")
print(random_array)
print("Shape:", random_array.shape)
print("Overall Average:", random_array.mean())
print("Average per Row:", random_array.mean(axis=1))
print("Average per Column:", random_array.mean(axis=0))

Arr1=np.arange(20)
print (Arr1, type (Arr1))


Arr2 = np.arange(1,21)
print (Arr2, type (Arr2))
print (Arr2.dtype)

Arr5 = np.array([1.1,2.1,3.1])
Arr6 = Arr5.astype('i')
print (Arr6)
print (Arr6.dtype)