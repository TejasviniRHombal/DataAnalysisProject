import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#step 1 : upload the data
data=pd.read_csv("/Users/tejasvinirhombal/Desktop/Netcraft/Indian_Traffic_Violations.csv")
#print(data)

#step 2 :  top 5 data will be display
#print (data.head())

#step 3 :  bottom  5 data will be display
#print (data.tail())

#step 4 : transfer the data to x and y  ( y we r doing this : to plot graph )
#x= data.head()
#y = data.tail()
#print(x)
#print(y)

#step 5 :  display the summary of the whole data  ( we get Mean,SD,min,25%,50%,75%,max )
#print(data.describe())

#step 6 : change the columns names
df=data[['Violation_ID','Violation_Type','Fine_Amount','Location','Vehicle_Type']]
df.columns=['Viol_ID','Viol_Type','Amount_Paid','State','Vehicle']
#print(df.head())
#print(df.tail())

#step 7:
#today = df[df['Viol_Type'] == 'No Seatbelt']
#print(today)


#step 8:
maxViol_Type = df.sort_values(by='Viol_Type', ascending=False)
#print(maxViol_Type)

#step 9 :Slicing
tsd=maxViol_Type[0:5]
print(tsd)
tsd=maxViol_Type[0:10]
print(tsd)

#step 10 :
sns.barplot(x='Violation_Type', y='Fine_Amount', data=data, hue='Violation_Type')
plt.show()