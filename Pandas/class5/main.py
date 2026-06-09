# 1:Empty cells(missing values)
Data=NaN

# Wrong format data
2026/12/20

# wrong data
Duran=450

# Duplicabtes
60 '2026/12/12' 100 120 250.7

coloum Name   Meaning
Duration       Workout Time(minutes)
Date           workout date
Pulse          Heart rate




# missing values check
df.isnull()

# remove missing values
df.dropna()


# missing values fill
df.fillna(0)


# wrong format fix
df["Date"]=pd.to_datetime(df["Date"])

# wrong data fix
df.loc[7,"Duration"]=60

# duplicate check krna
df.duplicated()

# duplicates remove
df.drop_duplicates()