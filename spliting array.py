import numpy as np

arr=np.array([1,2,3,4,5,6,7,8,9,10])
newarr=np.array_split(arr,4)

print(newarr)

arr1=np.array([1,2,3,4,5,6,7,8,9])
newarr1=np.array_split(arr1,3)

print(newarr1[0])
print(newarr1[1])
print(newarr1[2])
