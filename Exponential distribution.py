from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

x=random.exponential(scale=5,size=4)
print(x)

sns.displot(random.exponential(scale=5,size=(10)),kind="kde")
plt.show()
