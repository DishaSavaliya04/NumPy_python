import matplotlib.pyplot as plt
import seaborn as sns
from numpy import random

sns.displot(random.uniform(10,15,size=100))
plt.show()
