from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="ishu18",
    database="inventory_db"
)

cursor = db.cursor()

# Home Page
@app.route('/')
def index():
    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()
    return render_template("index.html", products=data)

# Add Product
@app.route('/add', methods=['POST'])
def add_product():
    name = request.form['name']
    category = request.form['category']
    price = request.form['price']
    quantity = request.form['quantity']

    query = "INSERT INTO products (name, category, price, stock_quantity) VALUES (%s,%s,%s,%s)"
    cursor.execute(query, (name, category, price, quantity))
    db.commit()

    return "Product Added Successfully!"

if __name__ == '__main__':
    app.run(debug=True)
