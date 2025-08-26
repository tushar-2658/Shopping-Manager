from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
@app.route('/home')
def home_page():
    return render_template('home.html')

@app.route('/market')
def market_page():
    items = [
        {'id':1, 'name':'Phone', 'price':1000},
        {'id':2, 'name':'Laptop', 'price':2000},
        {'id':3, 'name':'Tablet', 'price':1500}
    ]
    return render_template('market.html', items = items)