from extensions import db



class Marks(db.Model):
    __tablename__ = "marks"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable=False)

    internal_exam1 = db.Column(db.Float, nullable=False)
    internal_exam2 = db.Column(db.Float, nullable=False)

    student = db.relationship("User", foreign_keys=[student_id])

    def total_internal(self):
        return self.internal_exam1 + self.internal_exam2

    def convert_to_20(self):
        # Assuming each exam is out of 50 (Total 100)
        total = self.total_internal()
        return (total / 100) * 20

    def __repr__(self):
        return f"<Marks Student:{self.student_id} Subject:{self.subject_id}>"
