from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

x=random.rayleigh(scale=2)
print(x)

sns.displot(random.rayleigh(scale=4,size=(10)),kind="kde")
plt.show()

