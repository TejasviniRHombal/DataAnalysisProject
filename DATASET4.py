import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#step 1 : upload the data
data=pd.read_csv("/Users/tejasvinirhombal/Desktop/Netcraft/india_cancer_patients_2022_2025.csv")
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
df=data[['Patient_ID','Gender','City','Cancer_Type','Treatment_Type','Survival_Months']]
df.columns=['P_ID','Sex','Location','C_type','Treat_Type','Sur_Mon']
#print(df.head())
#print(df.tail())

#step 7:
#today = df[df['C_type'] == 'Stomach Cancer']
#print(today)


#step 8:
maxC_type = df.sort_values(by='C_type', ascending=False)
#print(maxC_type)

#step 9 :Slicing
#tsd=maxC_type[0:5]
#print(tsd)
#tsd=maxC_type[0:10]
#print(tsd)

#step 10 :
sns.barplot(x='Cancer_Type', y='Survival_Months', data=data)
plt.show()