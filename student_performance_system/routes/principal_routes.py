from flask import Blueprint, render_template
from flask_login import login_required
from utils.decorators import role_required
from models.user import User
from models.department import Department
from models.prediction import Prediction
from models.attendance import Attendance
from models.marks import Marks

principal_bp = Blueprint("principal", __name__, url_prefix="/principal")



# =========================
# Principal Dashboard
# =========================
@principal_bp.route("/dashboard")
@login_required
@role_required("principal")
def dashboard():

    total_students = User.query.filter_by(role="student").count()
    total_teachers = User.query.filter_by(role="teacher").count()
    total_departments = Department.query.count()
    total_predictions = Prediction.query.count()

    return render_template(
        "principal/principal_dashboard.html",
        total_students=total_students,
        total_teachers=total_teachers,
        total_departments=total_departments,
        total_predictions=total_predictions
    )

# =========================
# View All Students
# =========================
@principal_bp.route("/students")
@login_required
@role_required("principal")
def view_students():

    students = User.query.filter_by(role="student").all()

    return render_template("principal/students.html", students=students)


# =========================
# View All Predictions
# =========================
@principal_bp.route("/predictions")
@login_required
@role_required("principal")
def view_predictions():

    predictions = Prediction.query.all()

    return render_template("principal/predictions.html", predictions=predictions)
