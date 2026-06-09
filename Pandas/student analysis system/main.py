# import pandas as pd

# # 1. Load data
# df = pd.read_csv('data.csv')
# print("Original :\n", df)

# # 2. Fill missing values (reassigning to df)
# # We fill NaNs in 'Marks' with the mean of 'Marks'
# df['Marks'] = df['Marks'].fillna(df['Marks'].mean())

# # 3. Remove duplicates (using inplace=True to modify original)
# df.drop_duplicates(inplace=True)

# # 4. Average Marks
# avg = df['Marks'].mean()
# print("\nAverage Marks:", avg)

# # 5. Top Student
# top = df.loc[df['Marks'].idxmax()]
# print("\nTop Student:\n", top)

# # 6. Final Cleaned Data
# print("\nCleaned Data :\n", df.to_string())






