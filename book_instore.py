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
    return render_template('book_instore.html')
@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
     t1 = request.form['t1']
     t2 = request.form['t2']
     t3 = request.form['t3']
     t4 = request.form['t4']
     t5 = request.form['t5']
     t6 = request.form['t6']
     t7 = request.form['t7']
     btn=request.form['b1']

    #Find the account_department id     
     if(btn.lower()=="find"):
      cur = mysql.connection.cursor()
      cur.execute("select * from account_department")
      data=cur.fetchall()
      html = "<table border=1>"
      html += "<tr><th>Book ID</th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td></tr>"
      html += "</table>"
      return html
     
  #To save the record
     if(btn.lower()=="save"):
      cur = mysql.connection.cursor()
      cur.execute("select * from book_instore")
      data=cur.fetchall()
      catid=0
      for row in data:
         if(row[0].lower()==t1.lower()):
          catid=1
          return "<h1>Record already exists</h1>"
      cur.close()
      cur = mysql.connection.cursor()
      if(catid==0):
        cur.execute("INSERT INTO book_instore VALUES('"+t1+"','"+t2+"','"+t3+"','"+t4+"','"+t5+"','"+t6+"','"+t7+"')")
        mysql.connection.commit()
        return "<h1>Record added successfully</h1>"
      cur.close()
      return redirect(url_for('index'))
     #To delete the record.......
     if(btn.lower()=="delete"):
      cur = mysql.connection.cursor()
      cur.execute("delete from book_instore where bookid ='"+t1+"'")
      mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
      #To update the record.......
     if(btn.lower()=="update"):
      cur = mysql.connection.cursor()
      cur.execute("update book_instore set serial_no='"+t2+"',title='"+t3+"',qty='"+t4+"',price='"+t5+"',categoryid='"+t6+"',pid='"+t7+"'  where bookid ='"+t1+"'")
      mysql.connection.commit()
      joptionpaint="Record updated successfully"
      cur.close()
      return redirect(url_for('index'))
     
     #Allsearch the record....
     if(btn.lower()=="allsearch"):
      cursor=mysql.connection.cursor()
      cursor.execute("select * from book_instore")
      data=cursor.fetchall() #here data=cursor is work as buffer
      cursor.close()
      return render_template('book_instore_allsearch.html',data=data)
            
    #Psearch the record
    if(btn.lower()=="psearch"):
     cursor=mysql.connection.cursor()
     cursor.execute("select * from book_instore where bookid='"+t1+"'")
     data=cursor.fetchall()
     cursor.close()
     return render_template('book_instore_allsearch.html',data=data)
    return "Sorry";
if __name__ == '__main__':
    app.run(debug=True,port=5002)

