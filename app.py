from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import mysql.connector

app = Flask(__name__)
app.secret_key = "supersecretkey"


# -----------------------------
# DATABASE CONNECTION
# -----------------------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="smart_ambulance",
    auth_plugin='mysql_native_password'
)

cursor = db.cursor(dictionary=True)


# -----------------------------
# HOME → REDIRECT TO LOGIN
# -----------------------------
@app.route("/")
def home():
    return redirect(url_for("login"))


# -----------------------------
# SINGLE LOGIN (DRIVER + CONTROL)
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        role = request.form.get("role")
        username = request.form.get("username")
        password = request.form.get("password")

        # DRIVER LOGIN
        if role == "driver":
            cursor.execute(
                "SELECT * FROM drivers WHERE username=%s AND password=%s",
                (username, password)
            )
            user = cursor.fetchone()

            if user:
                session.clear()
                session["role"] = "driver"
                session["user"] = user["username"]
                return redirect(url_for("driver_dashboard"))

        # CONTROL LOGIN
        elif role == "control":
            cursor.execute(
                "SELECT * FROM control_room WHERE badge_id=%s AND password=%s",
                (username, password)
            )
            user = cursor.fetchone()

            if user:
                session.clear()
                session["role"] = "control"
                session["user"] = user["badge_id"]
                return redirect(url_for("control_dashboard"))

        return "❌ Invalid Login Credentials"

    return render_template("login.html")


# -----------------------------
# DRIVER SIGNUP
# -----------------------------
@app.route("/driver_signup", methods=["GET", "POST"])
def driver_signup():
    if request.method == "POST":
        data = request.form

        try:
            query = """
            INSERT INTO drivers 
            (name, phone, email, address, license, experience, username, password, vehicle_id, vehicle_type, hospital, location)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """

            values = (
                data.get("name"),
                data.get("phone"),
                data.get("email"),
                data.get("address"),
                data.get("license"),
                data.get("experience"),
                data.get("username"),
                data.get("password"),
                data.get("vehicle_id"),
                data.get("vehicle_type"),
                data.get("hospital"),
                data.get("location")
            )

            cursor.execute(query, values)
            db.commit()

            # ✅ AUTO LOGIN
            session.clear()
            session["role"] = "driver"
            session["user"] = data.get("username")

            return redirect(url_for("driver_dashboard"))

        except Exception as e:
            return f"Error: {e}"

    return render_template("driver_signup.html")
# -----------------------------
# CONTROL SIGNUP
# -----------------------------
@app.route("/control_signup", methods=["GET", "POST"])
def control_signup():
    if request.method == "POST":
        data = request.form

        try:
            query = """
            INSERT INTO control_room 
            (name, badge_id, password, station, location, shift, phone, email)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """

            values = (
                data.get("name"),
                data.get("badge_id"),
                data.get("password"),
                data.get("station"),
                data.get("location"),
                data.get("shift"),
                data.get("phone"),
                data.get("email")
            )

            cursor.execute(query, values)
            db.commit()

            # ✅ AUTO LOGIN
            session.clear()
            session["role"] = "control"
            session["user"] = data.get("badge_id")

            return redirect(url_for("control_dashboard"))

        except Exception as e:
            return f"Error: {e}"

    return render_template("control_signup.html")
# -----------------------------
# DRIVER DASHBOARD
# -----------------------------
@app.route("/driver_dashboard")
def driver_dashboard():
    if session.get("role") != "driver":
        return redirect(url_for("login"))

    cursor.execute(
        "SELECT * FROM drivers WHERE username=%s",
        (session.get("user"),)
    )
    user = cursor.fetchone()

    return render_template("driver_dashboard.html", user=user)


# -----------------------------
# CONTROL DASHBOARD
# -----------------------------
@app.route("/control_dashboard")
def control_dashboard():
    if session.get("role") != "control":
        return redirect(url_for("login"))

    return render_template("control_dashboard.html")


# -----------------------------
# LIVE TRACKING API (DRIVER SENDS DATA)
# -----------------------------
@app.route("/update_location", methods=["POST"])
def update_location():
    data = request.json

    try:
        cursor.execute("""
            INSERT INTO ambulance_tracking (vehicle_id, latitude, longitude, speed)
            VALUES (%s,%s,%s,%s)
            ON DUPLICATE KEY UPDATE
            latitude=%s, longitude=%s, speed=%s
        """, (
            data["vehicle_id"],
            data["lat"],
            data["lng"],
            data["speed"],
            data["lat"],
            data["lng"],
            data["speed"]
        ))

        db.commit()
        return jsonify({"status": "updated"})

    except Exception as e:
        return jsonify({"error": str(e)})


# -----------------------------
# CONTROL FETCHES ALL AMBULANCES
# -----------------------------
@app.route("/get_ambulances")
def get_ambulances():
    cursor.execute("SELECT * FROM ambulance_tracking")
    data = cursor.fetchall()
    return jsonify(data)


# -----------------------------
# LOGOUT
# -----------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# -----------------------------
# RUN SERVER
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)