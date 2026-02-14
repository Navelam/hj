from extensions import db

from datetime import datetime


class Prediction(db.Model):
    __tablename__ = "predictions"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable=False)

    attendance_percentage = db.Column(db.Float, nullable=False)
    internal_score_20 = db.Column(db.Float, nullable=False)

    risk_level = db.Column(db.String(20), nullable=False)
    # Possible values:
    # "Low Risk"
    # "Medium Risk"
    # "High Risk"

    predicted_on = db.Column(db.DateTime, default=datetime.utcnow)

    student = db.relationship("User", foreign_keys=[student_id])
    subject = db.relationship("Subject", foreign_keys=[subject_id])

    def __repr__(self):
        return f"<Prediction Student:{self.student_id} Risk:{self.risk_level}>"
