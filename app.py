from flask import Flask, render_template, request, make_response
import csv
import io

app = Flask(__name__)

SUBJECTS = ["Tamil", "English", "Mathematics", "Science", "Social Science"]

def calculate_result(name, roll_no, marks):
    total = sum(marks)
    average = total / len(marks)
    passed = all(mark >= 35 for mark in marks)

    if not passed:
        grade = "F"
        status = "Fail"
    elif average >= 90:
        grade = "A+"
        status = "Pass"
    elif average >= 80:
        grade = "A"
        status = "Pass"
    elif average >= 70:
        grade = "B"
        status = "Pass"
    elif average >= 60:
        grade = "C"
        status = "Pass"
    elif average >= 50:
        grade = "D"
        status = "Pass"
    else:
        grade = "E"
        status = "Pass"

    return {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "subjects": SUBJECTS,
        "total": total,
        "average": round(average, 2),
        "grade": grade,
        "status": status,
        "failed_subjects": [SUBJECTS[i] for i, mark in enumerate(marks) if mark < 35],
    }

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        name = request.form.get("student_name", "").strip()
        roll_no = request.form.get("roll_no", "").strip()
        raw_marks = [request.form.get(f"mark_{i}", "").strip() for i in range(len(SUBJECTS))]

        if not name or not roll_no:
            error = "Please enter the student's name and roll number."
        else:
            try:
                marks = [int(value) for value in raw_marks]
                if any(mark < 0 or mark > 100 for mark in marks):
                    raise ValueError
                result = calculate_result(name, roll_no, marks)
            except ValueError:
                error = "Enter a whole-number mark from 0 to 100 for every subject."

    return render_template("index.html", subjects=SUBJECTS, result=result, error=error)

@app.route("/download", methods=["POST"])
def download():
    name = request.form.get("student_name", "").strip()
    roll_no = request.form.get("roll_no", "").strip()
    try:
        marks = [int(request.form.get(f"mark_{i}", "")) for i in range(len(SUBJECTS))]
        if not name or not roll_no or any(m < 0 or m > 100 for m in marks):
            raise ValueError
    except ValueError:
        return "Invalid student details or marks.", 400

    result = calculate_result(name, roll_no, marks)
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Student Name", "Roll Number", *SUBJECTS, "Total", "Average", "Grade", "Status"])
    writer.writerow([result["name"], result["roll_no"], *marks, result["total"],
                     result["average"], result["grade"], result["status"]])

    response = make_response(output.getvalue())
    response.headers["Content-Type"] = "text/csv; charset=utf-8"
    response.headers["Content-Disposition"] = "attachment; filename=student_grade_report.csv"
    return response

if __name__ == "__main__":
    app.run(debug=True)
