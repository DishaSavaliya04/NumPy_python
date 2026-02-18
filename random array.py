from numpy import random

x=random.randint(100)
print(x)

# 0 to 1
x1=random.rand(2)
print(x1)

x2=random.randint(100, size=(5))
print(x2)

x3=random.choice([3,5,7,4,2])
print(x3)

x4=random.choice([3,5,7,4,2],size=(3,5))
print(x4)

