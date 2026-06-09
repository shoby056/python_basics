import pandas as pd
# remove raws empty cells (dropna)
# df=pd.read_csv("data.csv")
# # new_df=df.dropna()
# df.dropna(inplace=True)
# print(df.to_string())

# replace empty values (fillna)
# df=pd.read_csv("data.csv")
# # print(df.to_string())
# df.fillna({"Colories":17},inplace=True)
# print(df.to_string())

# Mean() sum of all values / total number of values
# df=pd.read_csv('data.csv')
# x=df["Calories"].mean()
# df.fillna({"Calories": x}, inplace=True)
# print(df.to_string())

# median() Middle value (jab data sorted ho)
# df=pd.read_csv('data.csv')
# x=df["Calories"].median()
# df.fillna({"Calories": x}, inplace=True)
# print(df.to_string())


# mode() most repeated value
# df=pd.read_csv('data.csv')
# x=df["Calories"].mode()[0]
# df.fillna({"Calories": x}, inplace=True)
# print(df.to_string())

# '2020/12/01'
# 2020/12/26



df = pd.read_csv("data1.csv")

df["Date"] = pd.to_datetime(df["Date"], format="mixed")

df.dropna(subset=["Date"], inplace=True)

print(df.to_string())