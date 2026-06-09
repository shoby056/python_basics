# import pandas as pd
# df=pd.read_csv('data.csv')
# print(df.corr())



# plotting
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('data.csv')
# df.plot()
# plt.show()


# Scatter plot
# df.plot(kind='scatter',x='Duration',y='Calories')
# plt.show()


# histogram
df["Duration"].plot(kind='hist')
plt.show()