import pandas as pd
filedata = pd.read_csv('sample.csv')
print(filedata.head())
# print(filedata.info())
# print(filedata.describe())
# print(filedata['Department'].unique())
# l1 = filedata['Department'].unique()
# print(l1[1])
marketing_team = filedata[filedata['Department']=='Marketing']
print(marketing_team)

lowsal = filedata[filedata['Salary'] > 40000]
print(lowsal)