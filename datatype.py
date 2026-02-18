import numpy as np

arr=np.array([1.5j,2,3,4,5,6,7])
arr1=np.array([1.5,2,3,4,5,6,7])
arr2=np.array(['apple','grapes','orange'])
arr3=np.array([1,2,3,0,5])
newarr=arr3.astype(bool)

print(arr.dtype)
print(arr1.dtype)
print(arr2.dtype)

print(newarr)
print(newarr.dtype)
