import pandas as pd


pd.options.display.max_rows=90
df=pd.read_csv('data.csv')
print(df.to_string())


# df.head()
# df.tail()
# df.simple()
{
    "Name":["Ali","hasan","hussain"],
    "age":[22,44,88],
    "city":["khi","isl","lhr"]
}