import numpy as np
print (np.__version__)

a = np.array([14, 652, 5653, 54, 5])
print (a, type(a))

print (a.shape)

b = np.array([[1, 2, 3], [4, 5, 6]])
print (b, type(b))
print (b.shape)
print (b)

Arr1= np.zeros((3, 4))
print (Arr1)

Arr1[0][0] = 5
print (Arr1)

Arr2 = np.zeros((3, 4))
Arr2[0][0] = 10
print (Arr2, type(Arr2))


Arr6 = np.arange(1, 10, 2)
print (Arr6, type(Arr6))

Arr7 = np.random.randint(1, 100, size=(3, 4))
print (Arr7, type(Arr7))    

Arr8 = np.eye(3)
print (Arr8, type(Arr8))
