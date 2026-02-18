from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

x=random.logistic(0,1,5)
print(x)

sns.displot(random.logistic(loc=2,scale=10,size=100),kind="kde")

plt.show()


