from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

x1=random.zipf(a=3,size=4)
print(x1)


sns.displot(random.zipf(a=4, size=100))
plt.show()




