from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL
app = Flask(__name__)
# MySQL configurations
app.config['MYSQL_HOST'] = '127.0.0.1'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '1234'
app.config['MYSQL_DB'] = 'project'
mysql = MySQL(app)
@app.route('/')

def index():
    return render_template('director.html')
@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
     num1 = request.form['num1']
     num2 = request.form['num2']
     btn=request.form['b1']
     if(btn.lower()=="save"):
      cur = mysql.connection.cursor()
      cur.execute("INSERT INTO director VALUES('"+num1+"',"+num2+")")
      mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
     if(btn.lower()=="delete"):
      cur = mysql.connection.cursor()
      cur.execute("delete from director where did ='"+num1+"'")
      mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
     if(btn.lower()=="update"):
      cur = mysql.connection.cursor()
      cur.execute("update director set dsalary="+num2+" where did ='"+num1+"'")
      mysql.connection.commit()
      cur.close()
      return redirect(url_for('index'))
      #Allsearch the record
     if(btn.lower()=="allsearch"):
      cur=mysql.connection.cursor()
      cur.execute("SELECT * FROM director")
      data=cur.fetchall()
      cur.close()
      return render_template('allsearch.html',data=data)
     if(btn.lower()=="psearch"):
      cur=mysql.connection.cursor()
      cur.execute("SELECT * FROM director where did='"+num1+"'")
      data=cur.fetchall()
      cur.close()
      return render_template('allsearch.html',data=data)


if __name__ == '__main__':
    app.run(debug=True)





 
