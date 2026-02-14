from flask import Flask
from config import Config
from extensions import db, login_manager


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    # Import models
    from models.user import User
    from models.department import Department
    from models.subject import Subject
    from models.attendance import Attendance
    from models.marks import Marks
    from models.prediction import Prediction
    from models.notification import Notification
    from models.exam import ExamTimetable, RoomAllocation

    # Import and register blueprints
    from routes.auth_routes import auth_bp
    from routes.principal_routes import principal_bp
    from routes.hod_routes import hod_bp
    from routes.teacher_routes import teacher_bp
    from routes.student_routes import student_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(principal_bp)
    app.register_blueprint(hod_bp)
    app.register_blueprint(teacher_bp)
    app.register_blueprint(student_bp)

    # Create tables
    with app.app_context():
        db.create_all()
        
    return app


# Run Application
if __name__ == "__main__":
    app = create_app()
    print(app.url_map)
    app.run(debug=True)
