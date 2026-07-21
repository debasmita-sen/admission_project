from flask import Flask, render_template, request

app=Flask(__name__)

@app.route('/')
def index():
    '''
    This is the home page
    '''
    return render_template('home.html')

@app.route('/data')
def display():
    '''
    This is the info page
    '''
    return render_template('info.html')

@app.route("/callme")
def call():
    name=request.args.get('person_name')
    add=request.args.get('person_address')
    return "<h2>{} stays in {}.</h2>",format(name,add)

if __name__=="__main__":
    app.run(debug=True)