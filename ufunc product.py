import numpy as np

arr=np.array([1,4,7,5,8])

newarr = np.prod(arr)
print(newarr)


arr1=np.array([1,4,7,5,8])
arr2=np.array([3,4,5,2,6])

newarr1 = np.prod([arr1,arr2])
print(newarr1)


arr3=np.array([1,4,7,5,8])

newarr2 = np.cumprod(arr3)
print(newarr2)