from extensions import db

from datetime import datetime


class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Who created the notification
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    # Target audience
    role_target = db.Column(db.String(20), nullable=True)
    # Example:
    # "all"
    # "student"
    # "teacher"
    # "department"

    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"), nullable=True)

    def __repr__(self):
        return f"<Notification {self.title}>"
