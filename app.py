from flask import Flask,render_template,request,redirect
import mysql.connector
app=Flask(__name__)

# route for register.html page

@app.route('/')
def Home():
    return render_template('register.html')

#route for collecting data from form and insert into db

@app.route('/register',methods=['POST'])
def StudentRegister():
    #estabilish the connection
    mydb=mysql.connector.connect(
        host='localhost',
        user='root',
        password='Satya@@1903',
        database='college'

    )

    #collecting data from form:
    sir=int(request.form['sir'])
    sname=request.form['sname']
    sbranch=request.form['sbranch']
    smarks=int(request.form['smarks']  )
    spno=request.form['spno']




    #Create cursor object and excute quaries and commit
    cursor=mydb.cursor()
    cursor.execute("insert into studentpfs(sir,sname,sbranch,smarks,spno)  values(%s,%s,%s,%s,%s)",(sir,sname,sbranch,smarks,spno))
    mydb.commit() # to save the data in db
    cursor.close()
    return redirect('/dashboard'
    )



@app.route('/dashboard')
def Dashboard():
    mydb = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Satya@@1903',
        database='college'
    )

    cursor = mydb.cursor()
    cursor.execute("SELECT * FROM studentpfs")
    students = cursor.fetchall()

    cursor.close()
    mydb.close()

    return render_template('dashboard.html', students=students)


# route for send data to html page
@app.route('/view')
def SendData():
    #estabilish the connection
    mydb=mysql.connector.connect(
        host='localhost',
        user='root',
        password='Satya@@1903',
        database='college'

    )

    #create cursor object, excecute quaires and commit
    cursor=mydb.cursor()
    cursor.execute("select * from studentpfs")
    data=cursor.fetchall()
    cursor.close()
    return render_template('view.html',students=data)


#Update form


@app.route('/update/<int:sir>')
def OpenUpdateForm(sir):
    mydb = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Satya@@1903',
        database='college'
    )
    cursor = mydb.cursor()
    cursor.execute("SELECT * FROM studentpfs WHERE sir=%s", (sir,))
    student = cursor.fetchone()
    cursor.close()
    mydb.close()
    return render_template('update.html', student=student)


@app.route('/update', methods=['POST'])
def Update():
    mydb = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Satya@@1903',
        database='college'
    )

    sir = request.form['sir']
    sname = request.form['sname']
    sbranch = request.form['sbranch']
    smarks = request.form['smarks']
    spno = request.form['spno']

    cursor = mydb.cursor()
    cursor.execute("""
        UPDATE studentpfs
        SET sname=%s, sbranch=%s, smarks=%s, spno=%s
        WHERE sir=%s
    """, (sname, sbranch, smarks, spno, sir))

    mydb.commit()
    cursor.close()
    mydb.close()

    return render_template("update_success.html")
# -------------------------
# Open Delete Confirmation Page
# -------------------------
@app.route('/delete/<int:sir>')
def DeleteForm(sir):
    mydb = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Satya@@1903',
        database='college'
    )
    cursor = mydb.cursor()

    cursor.execute("SELECT * FROM studentpfs WHERE sir=%s", (sir,))
    student = cursor.fetchone()

    cursor.close()
    mydb.close()

    return render_template('delete.html', student=student)


# -------------------------
# Delete Student
# -------------------------
@app.route('/delete', methods=['POST'])
def Delete():
    mydb = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Satya@@1903',
        database='college'
    )
    cursor = mydb.cursor()

    sir = request.form['sir']

    cursor.execute("DELETE FROM studentpfs WHERE sir=%s", (sir,))

    mydb.commit()
    cursor.close()
    mydb.close()

    return render_template('delete_success.html')







if __name__=='__main__':
    app.run(debug=True)