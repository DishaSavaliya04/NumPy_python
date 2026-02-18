from numpy import random

x=random.multinomial(n=2,pvals=[1/2,1/2,1/2])
print(x)

x1=random.multinomial(n=2,pvals=[1/6,1/6,1/6])
print(x1)