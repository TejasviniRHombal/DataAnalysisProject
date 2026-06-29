import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#step 1 : upload the data
data = pd.read_csv("/Users/tejasvinirhombal/Desktop/Netcraft/district_level_latest.csv")
#print(data)

#step 2 :  top 5 data will be display
#print (data.head())

#step 3 :  bottom  5 data will be display
#print (data.tail())

#step 4 : transfer the data to x and y
#x= data.head()
#y = data.tail()
#print(x)
#print(y)

#step 5 :  display the summary of the whole data  ( we get Mean,SD,min,25%,50%,75%,max )
#print(data.describe())

#step 6 : change the columns names

df=data[['State','Confirmed','Deceased','Recovered',]]
df.columns=['St','Cfmd','Dth','Curd']

#step 7:
#today = df[df['Yr'] == 2024]
#print(today)

#step 8:
maxSt = df.sort_values(by='St', ascending=False)
#print(maxSt)

#step 9 :Slicing

tsd=maxSt[0:5]
print(tsd)
tsd=maxSt[0:10]
print(tsd)

#step 10 :
#sns.barplot(x='Yr', y='P_MMT', data=tsd)
#plt.show()

# step 11 :
sns.barplot(x='State', y='Deceased', data=data.groupby('State', as_index=False)['Deceased'].sum().sort_values('Deceased', ascending=False).head(10),hue="State")
plt.show()
