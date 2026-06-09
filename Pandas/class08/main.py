import pandas as pd
# df=pd.read_csv('data.csv')
# print(df.duplicated())

# df=pd.read_csv('data.csv')
# df.drop_duplicates(inplace=True)
# print(df.to_string())



# 1. Mistake: Unequal list lengths (Name has 4, Age has 3)
# Corrected: Added a fourth age for Ali
data = {
    'Name': ['Ali', 'Ahmed', 'Hussain', 'Ali'],
    'Age': [20, 23, 24, 20] 
}

df = pd.DataFrame(data)
print("Original Data:")
print(df)

print("\nDuplicate check:")
print(df.duplicated())

df.drop_duplicates(inplace=True)
print("\nAfter Deleting Duplicates:")
print(df)


