from numpy import random

x=random.choice([2,4,3,5],p=[0.1,0.4,0.3,0.2],size=(10))

print(x)

x1=random.choice([2,4,3,5],p=[0.1,0.4,0.3,0.2],size=(3,4))

print(x1)