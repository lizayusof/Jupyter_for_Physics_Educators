import pandas as pd

# Extract input data (original data)from the excel file.
# The name of the excel file is lsdata1.xlsx.
df=pd.read_excel(r'lsdata1.xlsx')

# The number of data points is n=10
# x is the data for x-axis (temperature).
# y is the data for y-axis (thermal conductance).
x=df['Temperature']
y=df['Conductance']

#to print the dataframe (df)
print(df)

#to print value x and y
print(x,y)
