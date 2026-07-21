from flask import Flask, render_template, request
import pandas as pd

app=Flask(__name__)
model=pd.read_pickle("debasmita.pickle")

@app.route("/")
def index():
    return render_template("input_marks.html")

@app.route("/register")
def process():
    gre=int(request.args.get("gre"))
    toefl=int(request.args.get("toefl"))
    cgpa=float(request.args.get("cgpa"))
    info=[gre,toefl,cgpa]
    #Predict chances
    result=model.predict([info])
    #c=result[0]*100:.2f
    return f"<center><h2>Chances are: {result[0]*100:.2f}%</center></h2>"



if __name__=="__main__":
    app.run(debug=True)