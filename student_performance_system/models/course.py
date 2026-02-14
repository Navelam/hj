from extensions import db



class Course(db.Model):
    __tablename__ = "courses"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), unique=True, nullable=False)
    code = db.Column(db.String(50), unique=True, nullable=False)

    subjects = db.relationship("Subject", backref="course", lazy=True)
    students = db.relationship("User", backref="course", lazy=True)

    def __repr__(self):
        return f"<Course {self.name}>"
