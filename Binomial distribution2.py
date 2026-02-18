import matplotlib.pyplot as plt
import seaborn as sns
from numpy import random

data={
    "normal": random.normal(loc=50, scale=5, size=100),
    "binomial": random.binomial(n=50, p=0.5, size=100)
}
sns.displot(data,kind="kde")

plt.show()