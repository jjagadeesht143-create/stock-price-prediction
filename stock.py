import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
data = pd.read_csv("stock.csv")
print(data.head())
print(data.info())
print(data.describe())
data = data[['Close']]
print(data.head())
plt.plot(data['Close'])
plt.title("Stock Closing Price")
plt.xlabel("Days")
plt.ylabel("Price")
plt.show()

