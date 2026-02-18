from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

x=random.pareto(a=4,size=5)
print(x)

sns.displot(random.pareto(a=4,size=100))
plt.show()

