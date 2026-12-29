import numpy as np
import pandas as pd 
import json
import matplotlib.pyplot as plt


a = pd.Series([5,10,15,20,50])
b = np.array([2,10,15,20,25])

plt.plot(a,b)
plt.show()