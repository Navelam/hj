from flask import Blueprint, render_template
from flask_login import login_required, current_user
from utils.decorators import role_required
from models.marks import Marks
from models.attendance import Attendance
from models.prediction import Prediction

student_bp = Blueprint("student", __name__, url_prefix="/student")


# Student Dashboard
@student_bp.route("/dashboard")
@login_required
@role_required("student")
def dashboard():
    return render_template("student/dashboard.html")


# View Attendance
@student_bp.route("/attendance")
@login_required
@role_required("student")
def attendance():
    records = Attendance.query.filter_by(student_id=current_user.id).all()
    return render_template("student/attendance.html", records=records)


# View Marks
@student_bp.route("/marks")
@login_required
@role_required("student")
def marks():
    marks = Marks.query.filter_by(student_id=current_user.id).all()
    return render_template("student/marks.html", marks=marks)


# View Performance
@student_bp.route("/performance")
@login_required
@role_required("student")
def performance():
    marks = Marks.query.filter_by(student_id=current_user.id).all()
    attendance = Attendance.query.filter_by(student_id=current_user.id).all()

    return render_template(
        "student/performance.html",
        marks=marks,
        attendance=attendance
    )


# View ML Prediction
@student_bp.route("/prediction")
@login_required
@role_required("student")
def prediction():
    prediction = Prediction.query.filter_by(student_id=current_user.id).first()
    return render_template("student/prediction.html", prediction=prediction)


# Download Report
@student_bp.route("/download-report")
@login_required
@role_required("student")
def download_report():
    return render_template("student/download_report.html")
