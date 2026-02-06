from flask import Flask,render_template,request,redirect
import mysql.connector
app= Flask(__name__)

#connecting To MYSQL
db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Kartavya@1",
    database="login_form"
)

cursor=db.cursor()


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/signup",methods=["GET,POST"])
def signup():
    if request.method=="POST":
        name=request.form["name"]
        email=request.form["email"]
        password=request.form["password"]

        cursor.execute(
            "INSERT INTO USERS(C_Name,C_email,password) VALUES (%s,%s,%s)",
            (name,email,password)
        )
        db.commit()
        return redirect("/login")
    return render_template("signup.html")
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method=="POST":
        email=request.form["email"]
        password=request.form["password"]

        cursor.execute(
            "SELECT * FROM USERS WHERE C_email=%s AND password=%s",
            (email,password)
    
        )
        user=cursor.fetchone()
        if user:
            return "LOGIN SUCCESFULL"
        else:
            return "INVALID email or Password"
    return render_template("login.html")


app.run(debug=True)

   


