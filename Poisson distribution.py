from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

x=random.poisson(lam=5,size=10)
print(x)

sns.displot(random.poisson(lam=10,size=100))

plt.show()

