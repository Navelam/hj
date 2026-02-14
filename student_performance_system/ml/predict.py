from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required
from app import db, login_manager
from models.user import User

auth_bp = Blueprint("auth", __name__)


# =========================
# User Loader (Flask-Login)
# =========================
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# =========================
# Login Route
# =========================
@auth_bp.route("/", methods=["GET", "POST"])
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            flash("Login Successful!", "success")

            # Role-based redirection
            if user.role == "principal":
                return redirect(url_for("principal.dashboard"))
            elif user.role == "hod":
                return redirect(url_for("hod.dashboard"))
            elif user.role == "teacher":
                return redirect(url_for("teacher.dashboard"))
            elif user.role == "student":
                return redirect(url_for("student.dashboard"))

        flash("Invalid email or password", "danger")

    return render_template("login.html")


# =========================
# Logout Route
# =========================
@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully", "info")
    return redirect(url_for("auth.login"))
