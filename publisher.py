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
    return render_template('publisher.html')
@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
     t1 = request.form['t1']
     t2 = request.form['t2']
     t3 = request.form['t3']
     t4 = request.form['t4']
     t5 = request.form['t5']
     btn=request.form['b1']

     #Find the publisher id     
     if(btn.lower()=="find"):
      cur = mysql.connection.cursor()
      cur.execute("select * from publisher")
      data=cur.fetchall()
      html = "<table border=1>"
      html += "<tr><th>Publisher ID</th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td></tr>"
      html += "</table>"
      return html
     
    #To save the record
     if(btn.lower()=="save"):
      cur = mysql.connection.cursor()
      cur.execute("select * from publisher")
      data=cur.fetchall()
      pubid=0
      for row in data:
         if(row[0].lower()==t1.lower()):
          pubid=1
          return "Record already exists"
      cur.close()
      cur = mysql.connection.cursor()
      if(pubid==0):
        cur.execute("INSERT INTO publisher VALUES('"+t1+"','"+t2+"','"+t3+"','"+t4+"','"+t5+"')")
        mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
     
     if(btn.lower()=="delete"):
      cur = mysql.connection.cursor()
      cur.execute("delete from publisher where pid ='"+t1+"'")
      mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
     
     if(btn.lower()=="update"):
      cur = mysql.connection.cursor()
      cur.execute("update publisher set name='"+t2+"',contact='"+t3+"',address='"+t4+"',email='"+t5+"' where pid ='"+t1+"'")
      mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
     
     #Allsearch the record....
     if(btn.lower()=="allsearch"):
      cursor=mysql.connection.cursor()
      cursor.execute("select * from publisher")
      data=cursor.fetchall()
      cursor.close()
      return render_template('publisher_allsearch.html',data=data)
     #Psearch the record
    if(btn.lower()=="psearch"):
     cursor=mysql.connection.cursor()
     cursor.execute("select * from publisher where pid='"+t1+"'")
     data=cursor.fetchall()
     cursor.close()
     return render_template('publisher_allsearch.html',data=data)
    return "Sorry";
if __name__ == '__main__':
    app.run(debug=True,port=5013)
