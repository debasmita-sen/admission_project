import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

#Read data from admission.csv

df=pd.read_csv("admission.csv")

#Consider only 3 features- Gre, Toefl, CGPA
#Chance is label

x=df[['Gre','Toefl','Cgpa']]
y=df['Chance']

#Split data into train and test
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=0)

#Fit or train the model
lr_model=LinearRegression()
lr_model.fit(x_train,y_train)

score=lr_model.score(x_train,y_train)
print(f"Accuracy with train data:{score:0.2f}")

#Evaluate Model using test data
y_pred=lr_model.predict(x_test)

#Find out accuracy with test data 
r2score = r2_score(y_test,y_pred)
print(f"Accuracy with test data :  {r2score:0.2f}")

# Pickle model
pd.to_pickle(lr_model,'debasmita.pickle')
print("Model is saved.............")