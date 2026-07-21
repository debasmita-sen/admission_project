import pandas as pd
model=pd.read_pickle('debasmita.pickle')

#Take input from user
gre=int(input("Enter Gre:"))
toefl=int(input("Enter Toefl:"))
cgpa=float(input("Enter CGPA:"))

#Predict chances
result=model.predict([[gre,toefl,cgpa]])
print(f"Chances are: {result[0]*100:.2f}%")

