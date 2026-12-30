import sqlite3
from flask import Flask, render_template, request, redirect, url_for

#connect to app
app = Flask(__name__)
app.config["DB"] = "bookings.db"

def getDb():
    conn = sqlite3.connect(app.config["DB"])
    conn.row_factory = sqlite3.Row
    return conn
def init_db():
    conn = getDb()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS services(
    id INTEGER NOT NULL PRIMARY KEY,
    name TEXT NOT NULL,
    minDuration INTEGER NOT NULL,
    price INTEGER NOT NULL
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER NOT NULL PRIMARY KEY,
    customerName TEXT NOT NULL,
    phone TEXT NOT NULL,
    serviceID INT NOT NULL,
    date TEXT NOT NULL,
    time TEXT NOT NULL,
    created TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (serviceID) REFERENCES services(id),
    UNIQUE(date,time))
    """)

    #establish the connection to the db and complete the sql query 
    conn.commit()
    #close the connection to the db
    conn.close()

def seedServices():

    #retrieve databse
    conn = getDb()

    #retrieve all services from db

    count = conn.execute("SELECT COUNT(*) FROM services").fetchone()[0]
    #count the services and insert 
    if count ==0:
        conn.executemany("INSERT INTO services(name,minDuration,price) VALUES (?,?,?)", 
                         [("Testing", 10,50.0),("Coding", 30,50.0),("Servicing", 10,50.0)]
                         )
        conn.commit()
    conn.close()

    #renderr services to the index page while maintaing htmk templagte 
    

    

#when we reach the website homepage we start with the root directory
#home page
@app.route("/")
def home():
    conn = getDb()
    services = conn.execute("SELECT * FROM services").fetchall()
    conn.close()
    #when we return we render a template
    return render_template("index.html", services=services,
                           error=request.args.get("error"),
                           success = request.args.get("success"),)

#WHEN POST CALL FUNCTION TO BOOK APPOINTMENT
@app.route("/book", methods=["POST"])
def book():
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    serviceID = request.form.get("serviceID", "")
    date = request.form.get("date", "")
    time = request.form.get("time", "")

    #data validation
    if not (name and phone and serviceID and date and time):
        return redirect(url_for("home", error="Please fill in every field"))

    #if filled, book appointment
    conn = getDb()
    try:
        conn.execute("INSERT INTO bookings(customerName,phone,serviceID,date,time)"
        "VALUES (?,?,?,?,?)", (name,phone,serviceID,date,time), )
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        return redirect(url_for("home", error="That time is already booked. Please pick another."))
    conn.close()
    return redirect(url_for("home", success = "Booking confirmed!"))    
    


#main method to run application
if __name__ == "__main__":
    init_db()
    seedServices()
    app.run(debug=True)

