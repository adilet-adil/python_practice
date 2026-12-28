import pandas as pd

data = [100,102,104,200,202]

series =pd.Series(data, index = ['a','b','c','d','e'])

# print(series.iloc[0])
# print(series.loc['a'])
# print(series[series >=200])

# series.loc['a']=99

# print(series)

# calories={'Day #1': 1750, "Day #2": 2100, "Day #3":1700}
# series =pd.Series(calories)
# print(series)

# print(series[series>2000])



###Data Frame###

data = {'Name':['SpongeBob','Patrick','Squidward'],
        'Age':[20,21,22]
}

df = pd.DataFrame(data, index = [1,2,3])
print(df)
print(df.loc[1])

#add a new column
df['gender'] = ['male','male','male']
print(df)

#add a new row
df.loc[4] = ['Sandy',25,'female']
print(df)