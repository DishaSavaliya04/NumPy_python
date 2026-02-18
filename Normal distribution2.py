import matplotlib.pyplot as plt
import seaborn as sns
from numpy import random

sns.displot(random.normal(size=100),kind="kde")

plt.show()
