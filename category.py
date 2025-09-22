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
    return render_template('category.html')
@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
     t1 = request.form['t1']
     t2 = request.form['t2']
     btn=request.form['b1']

  #Find the category id     
     if(btn.lower()=="find"):
      cur = mysql.connection.cursor()
      cur.execute("select * from category")
      data=cur.fetchall()
      html = "<table border=1>"
      html += "<tr><th>Category ID</th></tr>"
      for row in data:
        html += f"<tr><td>{row[0]}</td></tr>"
      html += "</table>"
      return html
     
  #To save the record
    if(btn.lower()=="save"):
      cur = mysql.connection.cursor()
      cur.execute("select * from category")
      data=cur.fetchall()
      catid=0
      for row in data:
         if(row[0].lower()==t1.lower()):
          catid=1
          return "Record already exists"
      cur.close()
      cur = mysql.connection.cursor()
      if(catid==0):
        cur.execute("INSERT INTO category VALUES('"+t1+"','"+t2+"')")
        mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
     
    if(btn.lower()=="delete"):
      cur = mysql.connection.cursor()
      cur.execute("delete from category where categoryid ='"+t1+"'")
      mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
    if(btn.lower()=="update"):
      cur = mysql.connection.cursor()
      cur.execute("update category set category_name='"+t2+"' where categoryid ='"+t1+"'")
      mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
    
     #Allsearch the record....
    if(btn.lower()=="allsearch"):
      cursor=mysql.connection.cursor()
      cursor.execute("select * from category")
      data=cursor.fetchall()
      cursor.close()
      return render_template('category_allsearch.html',data=data)
            
    #Psearch the record
    if(btn.lower()=="psearch"):
     cursor=mysql.connection.cursor()
     cursor.execute("select * from category where categoryid='"+t1+"'")
     data=cursor.fetchall()
     cursor.close()
     return render_template('category_allsearch.html',data=data)
    return "Sorry";
if __name__ == '__main__':
    app.run(debug=True,port=5005)
