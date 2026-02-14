from extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    role = db.Column(db.String(20), nullable=False)

    # Common login fields
    username = db.Column(db.String(100), nullable=True)
    email = db.Column(db.String(120), nullable=True)
    password_hash = db.Column(db.String(255), nullable=False)

    # Role specific fields
    name = db.Column(db.String(100), nullable=True)
    department = db.Column(db.String(100), nullable=True)
    subject = db.Column(db.String(100), nullable=True)
    student_id = db.Column(db.String(50), nullable=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<User {self.role}>"
