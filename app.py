from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample student data (stored in memory)
# Note: this list resets when the Flask server restarts.
students = [
    {"name": "John", "regno": 101, "cgpa": 8.5},
    {"name": "Arun", "regno": 102, "cgpa": 9.5}
]


@app.route("/")
def home():
    return render_template("index.html", students=students)


@app.route("/addStudent", methods=["POST"])
def save():
    name = request.form.get("name", "").strip()
    regno = request.form.get("regno", "").strip()
    cgpa = request.form.get("cgpa", "").strip()

    # Basic validation
    if not name or not regno or not cgpa:
        return redirect(url_for("home"))

    try:
        regno = int(regno)
        cgpa = float(cgpa)
    except ValueError:
        return redirect(url_for("home"))

    # Avoid duplicate register numbers
    if any(student["regno"] == regno for student in students):
        return redirect(url_for("home"))

    students.append({
        "name": name,
        "regno": regno,
        "cgpa": cgpa
    })
    return redirect(url_for("home"))


@app.route("/delete/<int:student_regno>", methods=["POST"])
def delete(student_regno):
    global students
    students = [
        student for student in students
        if student["regno"] != student_regno
    ]
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
