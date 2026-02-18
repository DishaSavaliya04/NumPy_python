from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

x=random.binomial(n=5,p=0.5,size=6)
print(x)

sns.displot(random.binomial(n=10,p=0.5,size=10))

plt.show()
