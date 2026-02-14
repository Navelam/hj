from extensions import db

from datetime import date


# =========================
# Exam Timetable Model
# =========================
class ExamTimetable(db.Model):
    __tablename__ = "exam_timetable"

    id = db.Column(db.Integer, primary_key=True)

    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable=False)
    exam_date = db.Column(db.Date, nullable=False)
    exam_time = db.Column(db.String(50), nullable=False)

    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    subject = db.relationship("Subject", foreign_keys=[subject_id])

    def __repr__(self):
        return f"<Exam {self.subject_id} on {self.exam_date}>"



# =========================
# Room Allocation Model
# =========================
class RoomAllocation(db.Model):
    __tablename__ = "room_allocation"

    id = db.Column(db.Integer, primary_key=True)

    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable=False)
    room_number = db.Column(db.String(50), nullable=False)

    allocated_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    subject = db.relationship("Subject", foreign_keys=[subject_id])

    def __repr__(self):
        return f"<Room {self.room_number} - Subject {self.subject_id}>"
