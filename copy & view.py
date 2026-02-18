import numpy as np
arr=np.array([1,2,3,4,5,6,7])

c=arr.copy()
v=arr.view()

arr[2]=50

print(arr)
print(c)
print(v)
