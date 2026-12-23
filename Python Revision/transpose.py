import numpy as np


Arr1= np.array([[1, 2, 3], [4, 5, 6]])
print ('before transpose', Arr1)
Arr2=Arr1.transpose()
print ('after transpose', Arr2)

Arr3= np.array(["1.1", "2.2", "3.3"])
print ("initial array", Arr3, type(Arr3))

x = (2.2, 3.3, 4.4)
a = np.array(x)
print ("tuple to array", a, type(a))


Arr1 = np.arange(1, 10, 2)
Arr2 = np.arange(1, 50, 2) 

array1 = np.array([[1, 2, 3], [4, 5, 6]])
array2 = np.array([[7, 8, 9], [10, 11, 12]])


result = array1 + array2

average = np.mean(result)

# Display the result and average
print("Result of adding two arrays:\n", result)
print("Average of the result:", average)


Arr1 = np.array([[1, 2, 3], [4, 5, 6]])
print (Arr1>2)




# Modern NumPy generator with a fixed seed for reproducibility
rng = np.random.default_rng(seed=42)

# Generate random numbers (e.g., 3x4 matrix in [-10, 10])
arr = rng.uniform(-10.0, 10.0, size=(3, 4))

# Element-wise comparisons against zero
is_positive = arr > 0
is_negative = arr < 0
is_zero = arr == 0

# Element-wise classification labels
labels = np.select(
    [is_positive, is_negative, is_zero],
    ["positive", "negative", "zero"],
    default="nan",
)

print("Array:\n", np.round(arr, 2))
print("\nPositive (> 0):\n", is_positive)
print("\nNegative (< 0):\n", is_negative)
print("\nLabels:\n", labels)