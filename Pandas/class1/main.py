import pandas as pd
mydataset={
    "cars":["bmw","vitz","porche"],
    "rank":[3,7,9]
}
myvar=pd.DataFrame(mydataset)
print(myvar)


print(pd.__version__)