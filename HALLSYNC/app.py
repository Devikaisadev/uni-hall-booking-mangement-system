from flask import render_template, request, redirect
from flask import session
from flask import Flask
from flask_mysqldb import MySQL
from config import Config

app = Flask(__name__)
app.secret_key = "1234567890"
app.config.from_object(Config)
mysql = MySQL(app)



def is_logged_in():
    return "user_id" in session


@app.route("/")
def home():
    cur = mysql.connection.cursor()

    cur.execute("""
        SELECT h.name, b.event_name, b.department, b.date,
               b.start_time, b.end_time,
               u.name, u.club_name
        FROM bookings b
        JOIN halls h ON b.hall_id = h.id
        JOIN users u ON b.user_id = u.id
    """)

    data = cur.fetchall()

    return render_template("home.html", bookings=data)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        club = request.form["club"]

        cur = mysql.connection.cursor()

        # Check president
        cur.execute("""
            SELECT * FROM club_presidents 
            WHERE president_name=%s AND president_email=%s
        """, (name, email))

        president = cur.fetchone()

        role = "president" if president else "student"

        # Insert user
        cur.execute("""
            INSERT INTO users (name, email, password, role, club_name)
            VALUES (%s, %s, %s, %s, %s)
        """, (name, email, password, role, club))

        mysql.connection.commit()

        # ✅ GET USER ID
        cur.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cur.fetchone()
        # ✅ SET SESSION PROPERLY
        session["user_id"] = user_id
        session["name"] = name
        session["email"] = email
        session["role"] = role
        session["club_name"] = club

        # ✅ REDIRECT
        return redirect("/")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cur = mysql.connection.cursor()

        cur.execute("""
            SELECT * FROM users 
            WHERE email=%s AND password=%s
        """, (email, password))

        user = cur.fetchone()

        if user:
            session["user_id"] = user[0]
            session["name"] = user[1]
            session["email"] = user[2]
            session["role"] = user[4]
            session["club_name"] = user[5]

            # ✅ REDIRECT
            return redirect("/")

        else:
            return "Invalid credentials"

    return render_template("login.html")


    
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/") 

@app.route("/dashboard")
def dashboard():
    if not is_logged_in():
        return redirect("/login")

    return f"""
    <h2>Welcome {session['user_name']}</h2>
    <p>Role: {session['role']}</p>
    <a href='/halls'>Go to Halls</a>
    """



@app.route("/profile")
def profile():
    if "email" not in session:
        return redirect("/login")

    user = {
        "name": session.get("name"),
        "email": session.get("email"),
        "role": session.get("role"),
        "club_name": session.get("club_name")
    }

    return render_template("profile.html", user=user)






@app.route("/halls")
def halls():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM halls")
    data = cur.fetchall()

    return render_template("halls.html", halls=data)










@app.route("/book/<int:hall_id>", methods=["GET", "POST"])
def book(hall_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    if session.get("role") != "president":
        return "Only presidents can book halls"

    if request.method == "POST":

        # ✅ DEFINE VARIABLES HERE
        event = request.form["event_name"]
        date = request.form["date"]
        start = request.form["start_time"]
        end = request.form["end_time"]

        cur = mysql.connection.cursor()

        # CHECK CONFLICT
        cur.execute("""
            SELECT * FROM bookings
            WHERE hall_id=%s AND date=%s
            AND (%s < end_time AND %s > start_time)
        """, (hall_id, date, start, end))

        conflict = cur.fetchone()

        if conflict:
            return render_template("booking_result.html", status="error")

        # INSERT BOOKING
        cur.execute("""
            INSERT INTO bookings 
            (hall_id, user_id, event_name, department, date, start_time, end_time)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            hall_id,
            session["user_id"],
            event,
            session["club_name"],
            date,
            start,
            end
        ))

        mysql.connection.commit()

        # ✅ USE VARIABLES HERE (SAFE)
        return render_template(
            "booking_result.html",
            status="success",
            event=event,
            date=date,
            start=start,
            end=end
        )

    # ✅ GET REQUEST → JUST SHOW FORM
    return render_template("booking.html", hall_id=hall_id)













@app.route("/unbook/<int:booking_id>", methods=["POST"])
def unbook(booking_id):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="your_db"
    )
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE bookings
        SET status = 'cancelled'
        WHERE id = %s
    """, (booking_id,))

    conn.commit()
    cursor.close()
    conn.close()

    return redirect("/halls")






@app.route("/hall/<int:hall_id>")
def hall_view(hall_id):

    cur = mysql.connection.cursor()

    # get hall
    cur.execute("SELECT * FROM halls WHERE id=%s", (hall_id,))
    hall = cur.fetchone()

    # get bookings (may be empty)
    cur.execute("""
        SELECT event_name, date, start_time, end_time, department
        FROM bookings
        WHERE hall_id=%s
    """, (hall_id,))

    bookings = cur.fetchall()

    return render_template("hall_view.html", hall=hall, bookings=bookings)



if __name__ == "__main__":
    app.run(debug=True)