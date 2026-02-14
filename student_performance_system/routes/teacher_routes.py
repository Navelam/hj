from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from utils.decorators import role_required
from models.user import User
from models.subject import Subject
from models.attendance import Attendance
from extensions import db
from datetime import date

teacher_bp = Blueprint("teacher", __name__, url_prefix="/teacher")
# Teacher Dashboard
@teacher_bp.route("/dashboard")
@login_required
@role_required("teacher")
def dashboard():
    return render_template("teacher/dashboard.html")


# View Students
@teacher_bp.route("/students")
@login_required
@role_required("teacher")
def students():
    students = User.query.filter_by(role="student").all()
    return render_template("teacher/students.html", students=students)


# Mark Attendance
@teacher_bp.route("/mark-attendance", methods=["GET", "POST"])
@login_required
@role_required("teacher")
def mark_attendance():

    # Get subjects assigned to this teacher
    subjects = Subject.query.filter_by(teacher_id=current_user.id).all()

    selected_subject_id = request.args.get("subject_id")
    students = []

    if selected_subject_id:
        subject = Subject.query.get(selected_subject_id)

        # Get students of same department & semester
        students = User.query.filter_by(
            role="student",
            department_id=subject.department_id,
            semester=subject.semester
        ).all()

    # Save attendance
    if request.method == "POST":
        subject_id = request.form.get("subject_id")

        for student in students:
            status = request.form.get(f"status_{student.id}")

            # Prevent duplicate entry
            existing = Attendance.query.filter_by(
                student_id=student.id,
                subject_id=subject_id,
                date=date.today()
            ).first()

            if not existing:
                attendance = Attendance(
                    student_id=student.id,
                    subject_id=subject_id,
                    status=status
                )
                db.session.add(attendance)

        db.session.commit()
        flash("Attendance saved successfully!", "success")
        return redirect(url_for("teacher.mark_attendance"))

    return render_template(
        "teacher/mark_attendance.html",
        subjects=subjects,
        students=students,
        selected_subject_id=selected_subject_id
    )


# Add Marks
@teacher_bp.route("/add-marks")
@login_required
@role_required("teacher")
def add_marks():
    return render_template("teacher/add_marks.html")


# View Analytics
@teacher_bp.route("/analytics")
@login_required
@role_required("teacher")
def analytics():
    return render_template("teacher/analytics.html")


# Risk Alerts
@teacher_bp.route("/risk-alerts")
@login_required
@role_required("teacher")
def risk_alerts():
    return render_template("teacher/risk_alerts.html")


# Room Allocation
@teacher_bp.route("/room-allocation")
@login_required
@role_required("teacher")
def room_allocation():
    return render_template("teacher/room_allocation.html")


# Download Report
@teacher_bp.route("/download-report")
@login_required
@role_required("teacher")
def download_report():
    return render_template("teacher/download_report.html")
