from extensions import db
from datetime import date


class Attendance(db.Model):
    __tablename__ = "attendance"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable=False)

    date = db.Column(db.Date, default=date.today)
    status = db.Column(db.String(10), nullable=False)

    __table_args__ = (
        db.UniqueConstraint('student_id', 'subject_id', 'date', name='unique_attendance'),
    )

    # ONLY define relationship to User here
    student = db.relationship("User", backref="attendances")

    def __repr__(self):
        return f"<Attendance {self.student_id} - {self.subject_id} - {self.status}>"
