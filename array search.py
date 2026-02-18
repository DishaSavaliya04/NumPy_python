# return index

import numpy as np

arr=np.array([1,2,3,3,5,3])
x=np.where(arr==3)

print(x)

arr1=np.array([1,2,3,4,5,3])
a=np.where(arr1 %2 == 0)

print(a)

arr2 = np.array([1, 7, 9, 10,12])
b = np.searchsorted(arr2, 7, side='right')

print(b)