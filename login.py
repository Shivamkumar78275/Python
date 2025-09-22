from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL
app = Flask(__name__)
# MySQL configurations
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '1234'
app.config['MYSQL_DB'] = 'book'
mysql = MySQL(app)
@app.route('/')
def index():
    return render_template('login.html')
@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
     t1 = request.form['t1']
     t2 = request.form['t2']
     btn=request.form['b1']
     
     if(btn.lower()=="register"):
        return render_template('register.html')
     #Find the login id     
     if(btn.lower()=="login"):
      cur = mysql.connection.cursor()
      cur.execute("select * from login")
      data=cur.fetchall()      
      logid=0
      if btn == "Login":

       for row in data:
         if(row[0].lower()==t1.lower() and row[1].lower()==t2.lower()):
          logid=1
          return render_template('menu.html')
      cur.close()
      cur = mysql.connection.cursor()
      if(logid==0):
        return "id not match"
      mysql.connection.commit()
      cur.close()
    return redirect(url_for('index'))



@app.route('/account_department')
def account_department():
    return render_template('account_department.html')

@app.route('/book_instore')
def book_instore():
    return render_template('book_instore.html')

@app.route('/book_list')
def book_list():
    return render_template('book_list.html')

@app.route('/cart_item')
def cart_item():
    return render_template('cart_item.html')

@app.route('/category')
def category():
    return render_template('category.html')

@app.route('/invoice_item')
def invoice_item():
    return render_template('invoice_item.html')

@app.route('/invoice')
def invoice():
    return render_template('invoice.html')

@app.route('/manager')
def manager():
    return render_template('manager.html')

@app.route('/member_order')
def member_order():
    return render_template('member_order.html')

@app.route('/member')
def member():
    return render_template('member.html')

@app.route('/member_orderitem')
def member_orderitem():
    return render_template('member_orderitem.html')

@app.route('/order_to_publisher')
def order_to_publisher():
    return render_template('order_to_publisher.html')

@app.route('/publisher')
def publisher():
    return render_template('publisher.html')

@app.route('/shoppingcart')
def shoppingcart():
    return render_template('shoppingcart.html')

@app.route('/order_top_item')
def order_top_item():
    return render_template('order_top_item.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/special_search')
def special_search():
    return render_template('special_search.html')


if __name__ == '__main__':
     app.run(debug=True,port=5000)
