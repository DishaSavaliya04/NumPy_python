import numpy as np

arr=np.array([1,3,2,4])
arr1=np.array([5,6,7,8,9])

newarr=np.concatenate((arr,arr1))

print(newarr)

arr2=([[1,2,3],[4,5,6]])
arr3=([[7,8,9],[10,11,12]])

newarr1=np.concatenate((arr2,arr3),axis=1)
print(newarr1)

