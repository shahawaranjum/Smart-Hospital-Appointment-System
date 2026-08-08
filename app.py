from flask import Flask, render_template

app = Flask(__name__)

doctor_list = [
    {
        "name": "Dr. Anjali Sharma",
        "specialization": "Cardiologist",
        "image": "doctor1.jpg"
    },
    {
        "name": "Dr. Rahul Verma",
        "specialization": "Neurologist",
        "image": "doctor2.jpg"
    },
    {
        "name": "Dr. Priya Reddy",
        "specialization": "Dermatologist",
        "image": "doctor3.jpg"
    }
]


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/doctors")
def doctors_page():
    return render_template("doctors.html", doctors=doctor_list)


@app.route("/appointment")
def appointment():
    return render_template("appointment.html", doctors=doctor_list)


@app.route("/payment")
def payment():
    return render_template("payment.html")


if __name__ == "__main__":
    app.run(debug=True)