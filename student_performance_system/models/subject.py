from extensions import db



class Subject(db.Model):
    __tablename__ = "subjects"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(150), nullable=False)
    semester = db.Column(db.Integer, nullable=False)

    
    department_id = db.Column(db.Integer, db.ForeignKey("departments.id"), nullable=False)

    teacher_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    attendances = db.relationship("Attendance", backref="subject", lazy=True)
    marks = db.relationship("Marks", backref="subject", lazy=True)

    def __repr__(self):
        return f"<Subject {self.name} - Sem {self.semester}>"
