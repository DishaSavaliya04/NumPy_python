from numpy import random
import numpy as np

arr=np.array([2,5,3,4,6])

random.shuffle(arr)
print(arr)

# permutation:

arr1=np.array([1,2,4,3,5,7])

x=random.permutation(arr1)

print(x)
 
