from flask import Blueprint, render_template
from flask_login import login_required, current_user
from utils.decorators import role_required
from models.user import User

hod_bp = Blueprint("hod", __name__, url_prefix="/hod")


# HOD Dashboard
@hod_bp.route("/dashboard")
@login_required
@role_required("hod")
def dashboard():
    return render_template("hod/dashboard.html")


# View Department Students
@hod_bp.route("/department-students")
@login_required
@role_required("hod")
def department_students():
    students = User.query.filter_by(
        role="student",
        department_id=current_user.department_id
    ).all()

    return render_template("hod/department_students.html", students=students)
