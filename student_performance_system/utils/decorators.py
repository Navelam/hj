from functools import wraps
from flask import redirect, url_for, flash
from flask_login import current_user


def role_required(role):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):

            if not current_user.is_authenticated:
                flash("Please login first.", "warning")
                return redirect(url_for("auth.login"))

            if current_user.role != role:
                flash("Access Denied! Unauthorized Role.", "danger")
                return redirect(url_for("auth.login"))

            return func(*args, **kwargs)

        return wrapper
    return decorator
