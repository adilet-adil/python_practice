import pandas as pd

data = [100,102,104,200,202]

series =pd.Series(data, index = ['a','b','c','d','e'])

# print(series.iloc[0])
# print(series.loc['a'])
# print(series[series >=200])

# series.loc['a']=99

# print(series)

calories={'Day #1': 1750, "Day #2": 2100, "Day #3":1700}
series =pd.Series(calories)
print(series)

print(series[series>2000])