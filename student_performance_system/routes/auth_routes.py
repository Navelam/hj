from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required
from extensions import db, login_manager
from models.user import User

auth_bp = Blueprint("auth", __name__)


# =========================
# User Loader
# =========================
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@auth_bp.route("/")
def home():
    return render_template("index.html")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        role = request.form.get("role")
        password = request.form.get("password")

        user = User(role=role)
        user.set_password(password)

        # -------------------
        # Principal
        # -------------------
        if role == "principal":
            user.email = request.form.get("email")

        # -------------------
        # HOD
        # -------------------
        elif role == "hod":
            user.name = request.form.get("name")
            user.department = request.form.get("department")

        # -------------------
        # Teacher
        # -------------------
        elif role == "teacher":
            user.name = request.form.get("name")
            user.department = request.form.get("department")
            user.subject = request.form.get("subject")
            user.username = request.form.get("username")

        # -------------------
        # Student
        # -------------------
        elif role == "student":
            user.student_id = request.form.get("student_id")
            user.department = request.form.get("department")
            user.username = request.form.get("username")

        db.session.add(user)
        db.session.commit()

        return redirect(url_for("auth.login"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        role = request.form.get("role")
        password = request.form.get("password")

        user = None

        # ------------------------
        # PRINCIPAL LOGIN
        # ------------------------
        if role == "principal":
            email = request.form.get("email")
            user = User.query.filter_by(
                role="principal",
                email=email
            ).first()

        # ------------------------
        # HOD LOGIN
        # ------------------------
        elif role == "hod":
            name = request.form.get("name")
            department_id = request.form.get("department_id")

            user = User.query.filter_by(
    role="hod",
    name=name,
    department_id=department_id
).first()

        # ------------------------
        # TEACHER LOGIN
        # ------------------------
        elif role == "teacher":
            username = request.form.get("username")
            department = request.form.get("department")

            user = User.query.filter_by(
                role="teacher",
                username=username,
                department=department
            ).first()

        # ------------------------
        # STUDENT LOGIN
        # ------------------------
        elif role == "student":
            username = request.form.get("username")
            department = request.form.get("department")

            user = User.query.filter_by(
                role="student",
                username=username,
                department=department
            ).first()

        if user and user.check_password(password):

            login_user(user)

            if user.role == "principal":
                return redirect(url_for("principal.dashboard"))
            elif user.role == "hod":
                return redirect(url_for("hod.dashboard"))
            elif user.role == "teacher":
                return redirect(url_for("teacher.dashboard"))
            elif user.role == "student":
                return redirect(url_for("student.dashboard"))

        flash("Invalid credentials", "danger")

    return render_template("login.html")


# =========================
# Create User (All Roles)
# =========================
@auth_bp.route("/create-user", methods=["GET", "POST"])
def create_user():

    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        role = request.form.get("role")
        department_id = request.form.get("department_id")
        semester = request.form.get("semester")

        if User.query.filter_by(email=email).first():
            flash("Email already exists!", "danger")
            return redirect(url_for("auth.create_user"))

        new_user = User(
            name=name,
            email=email,
            role=role,
            department_id=int(department_id) if department_id else None,
            semester=int(semester) if semester else None
        )

        new_user.set_password(password)

        db.session.add(new_user)
        db.session.commit()

        flash(f"{role.capitalize()} account created successfully!", "success")
        return redirect(url_for("auth.create_user"))

    departments = Department.query.all()
    return render_template("register.html", departments=departments)



# =========================
# Logout
# =========================
@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully", "info")
    return redirect(url_for("auth.login"))
