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
    return render_template('special_search.html')
@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
     btn=request.form['b1']

#Find the Account Department id     
     if(btn.lower()=="search"):
      fieldnm = request.form['s2']
      value = request.form['t2']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from account_department where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html += "<tr><th> Account ID </th>"
      html+=" <th> Account Name </th>"
      html+="<th> Account Contact </th>"
      html+="<th> Invoice ID </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td></tr>"
      html += "</table>"
      return html
     

#Find the Book instore id     
     if(btn.lower()=="❤️search"):
      fieldnm = request.form['s3']
      value = request.form['t3']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from book_instore where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html += "<tr><th> Book ID </th>"
      html+=" <th> Serial No. </th>"
      html+="<th> Title </th>"
      html+="<th> Quantity </th>"
      html+=" <th> Price </th>"
      html+=" <th> Category ID </th>"
      html+="<th> Product ID </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td>"
        html += f"<td>{row[4]}</td>"
        html += f"<td>{row[5]}</td>"
        html += f"<td>{row[6]}</td></tr>"
      html += "</table>"
      return html

#Find the Booklist id     
     if(btn.lower()=="bsearch"):
      fieldnm = request.form['s4']
      value = request.form['t4']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from book_list where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html += "<tr><th> Book ID </th>"
      html+=" <th> Title </th>"
      html+="<th> Category </th>"
      html+="<th> Quantity </th>"
      html+="<th> Price </th>"
      html+="<th> Product ID </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td>"
        html += f"<td>{row[4]}</td>"
        html += f"<td>{row[5]}</td></tr>"
      html += "</table>"
      return html
     
#Find the Cart item id     
     if(btn.lower()=="csearch"):
      fieldnm = request.form['s5']
      value = request.form['t5']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from cart_item where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html += "<tr><th> Cart ID </th>"
      html+=" <th> Quantity </th>"
      html+="<th> Price </th>"
      html+="<th> Sc ID </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td></tr>"
      html += "</table>"
      return html
  
#Find the category id     
     if(btn.lower()=="casearch"):
      fieldnm = request.form['s6']
      value = request.form['t6']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from category where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html += "<tr><th> Category ID </th>"
      html+=" <th> CATEGORY NAME </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td></tr>"
      html += "</table>"
      return html
#**************************************************************************************
#Find the invoice Item id     
     if(btn.lower()=="imsearch"):
      fieldnm = request.form['s7']
      value = request.form['t7']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from invoice_item where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Invoice Item ID </th>"
      html+=" <th> Book Quantity </th>"
      html+="<th> Total Price </th>"
      html+="<th> Book ID </th>"
      html+="<th> Invoice ID </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td>"
        html += f"<td>{row[4]}</td></tr>"
      html += "</table>"
      return html
     
#Find the invoice id     
     if(btn.lower()=="isearch"):
      fieldnm = request.form['s8']
      value = request.form['t8']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from invoice where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Invoice ID </th>"
      html+=" <th> Invoice Date </th>"
      html+="<th> Total Amount </th>"
      html+="<th> Product ID </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td></tr>"
      html += "</table>"
      return html
     
#Find the Manager id     
     if(btn.lower()=="msearch"):
      fieldnm = request.form['s9']
      value = request.form['t9']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from manager where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Manager ID </th>"
      html+=" <th> Name </th>"
      html+="<th> Contact Number </th>"
      html+="<th> Addres </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td></tr>"
      html += "</table>"
      return html

#Find the Member order    
     if(btn.lower()=="mosearch"):
      fieldnm = request.form['s10']
      value = request.form['t10']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from member_order where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Order ID </th>"
      html+=" <th> Pay Type </th>"
      html+="<th> Order Date </th>"
      html+="<th> Amount </th>"
      html+="<th> Status </th>"
      html+="<th> Member ID </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td>"
        html += f"<td>{row[4]}</td>"
        html += f"<td>{row[5]}</td></tr>"
      html += "</table>"
      return html     

#Find the Member order Item   
     if(btn.lower()=="misearch"):
      fieldnm = request.form['s11']
      value = request.form['t11']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from member_orderitem where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Item ID </th>"
      html+=" <th> Quantity </th>"
      html+="<th> Price </th>"
      html+="<th> Book ID </th>"
      html+="<th> Order ID </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td>"
        html += f"<td>{row[4]}</td></tr>"
      html += "</table>"
      return html     
     
#Find the Member    
     if(btn.lower()=="masearch"):
      fieldnm = request.form['s12']
      value = request.form['t12']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from member where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Member ID </th>"
      html+=" <th> Name </th>"
      html+="<th> Contact </th>"
      html+="<th> Email </th>"
      html+="<th> Address </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td>"
        html += f"<td>{row[4]}</td></tr>"
      html += "</table>"
      return html     

#Find the Order to Publisher    
     if(btn.lower()=="osearch"):
      fieldnm = request.form['s13']
      value = request.form['t13']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from order_to_publisher where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Order To Pid </th>"
      html+=" <th> Date1 </th>"
      html+="<th> Total Amount </th>"
      html+="<th> Pid </th>"
      html+="<th> Mid </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td>"
        html += f"<td>{row[4]}</td></tr>"
      html += "</table>"
      return html     
     
#Find the Order top item    
     if(btn.lower()=="otsearch"):
      fieldnm = request.form['s14']
      value = request.form['t14']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from order_top_item where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Ordertop Item ID </th>"
      html+=" <th> Quantity </th>"
      html+="<th> Total Price </th>"
      html+="<th> OrderTop ID </th>"
      html+="<th> Bid </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td>"
        html += f"<td>{row[4]}</td></tr>"
      html += "</table>"
      return html     
     
#Find the publisher id   
     if(btn.lower()=="psearch"):
      fieldnm = request.form['s15']
      value = request.form['t15']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from publisher where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Publisher ID </th>"
      html+=" <th> Name </th>"
      html+="<th> Contact Number </th>"
      html+="<th> Address </th>"
      html+="<th> Email </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td>"
        html += f"<td>{row[4]}</td></tr>"
      html += "</table>"
      return html     
     
#Find the shopping_cart id     
     if(btn.lower()=="ssearch"):
      fieldnm = request.form['s16']
      value = request.form['t16']
      cursor=mysql.connection.cursor()
      cursor.execute("select * from shoppingcart where "+fieldnm+"='"+value+"'")
      data=cursor.fetchall()
      cursor.close()
      html = "<table border=1>"
      html+="<tr><th> Shopping ID </th>"
      html+=" <th> Date1 </th>"
      html+="<th> Amount </th>"
      html+="<th> Member ID </th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td>"
        html += f"<td>{row[1]}</td>"
        html += f"<td>{row[2]}</td>"
        html += f"<td>{row[3]}</td></tr>"
      html += "</table>"
      return html     
    return "Sorry";
if __name__ == '__main__':
    app.run(debug=True,port=5002)
