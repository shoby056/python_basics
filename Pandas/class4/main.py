import pandas as pd
df=pd.read_json('data.json')
print(df.to_string())

# 1.Viewing the data
# head()
# print(df.head(6))


# # 1.Viewing the last data
# # tail()
# print(df.tail())

# Data Information
# info()
print(df.info())