"""Database models for AI Academic Advisor."""
from app import db
from flask_login import UserMixin


class Student(UserMixin, db.Model):
    """Academic Summary Layer - Main student record with semester SGPA/CGPA."""
    __tablename__ = 'students'
    
    id = db.Column(db.Integer, primary_key=True)
    roll_no = db.Column(db.String(20), unique=True, nullable=False, index=True)
    name = db.Column(db.String(100), nullable=False)
    branch = db.Column(db.String(50), nullable=False)
    specialization = db.Column(db.String(100), default='')
    
    # Semester 1-8 SGPA and CGPA
    sem1_sgpa = db.Column(db.Float, default=0.0)
    sem1_cgpa = db.Column(db.Float, default=0.0)
    sem2_sgpa = db.Column(db.Float, default=0.0)
    sem2_cgpa = db.Column(db.Float, default=0.0)
    sem3_sgpa = db.Column(db.Float, default=0.0)
    sem3_cgpa = db.Column(db.Float, default=0.0)
    sem4_sgpa = db.Column(db.Float, default=0.0)
    sem4_cgpa = db.Column(db.Float, default=0.0)
    sem5_sgpa = db.Column(db.Float, default=0.0)
    sem5_cgpa = db.Column(db.Float, default=0.0)
    sem6_sgpa = db.Column(db.Float, default=0.0)
    sem6_cgpa = db.Column(db.Float, default=0.0)
    sem7_sgpa = db.Column(db.Float, default=0.0)
    sem7_cgpa = db.Column(db.Float, default=0.0)
    sem8_sgpa = db.Column(db.Float, default=0.0)
    sem8_cgpa = db.Column(db.Float, default=0.0)
    
    subjects = db.relationship('Subject', backref='student', lazy='dynamic', cascade='all, delete-orphan')
    attendance = db.relationship('Attendance', backref='student', lazy='dynamic', cascade='all, delete-orphan')
    
    def get_id(self):
        return str(self.id)
    
    def get_semester_data(self, sem_no):
        """Return (sgpa, cgpa) for given semester."""
        sgpa = getattr(self, f'sem{sem_no}_sgpa', 0.0)
        cgpa = getattr(self, f'sem{sem_no}_cgpa', 0.0)
        return sgpa, cgpa


class Subject(db.Model):
    """Detailed Academic Module - Subject-wise marks and grades."""
    __tablename__ = 'subjects'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    roll_no = db.Column(db.String(20), nullable=False, index=True)
    semester_no = db.Column(db.Integer, nullable=False)
    course_code = db.Column(db.String(20), nullable=False)
    course_name = db.Column(db.String(100), nullable=False)
    credits = db.Column(db.Float, nullable=False)
    internal_marks = db.Column(db.Float, default=0.0)
    external_marks = db.Column(db.Float, default=0.0)
    grade = db.Column(db.String(5), nullable=False)  # O, A+, A, B+, B, C, D, F
    
    __table_args__ = (
        db.UniqueConstraint('roll_no', 'semester_no', 'course_code', name='uq_subject'),
    )


class Attendance(db.Model):
    """Detailed Academic Module - Subject-wise attendance."""
    __tablename__ = 'attendance'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    roll_no = db.Column(db.String(20), nullable=False, index=True)
    semester_no = db.Column(db.Integer, nullable=False)
    course_code = db.Column(db.String(20), nullable=False)
    total_classes = db.Column(db.Integer, nullable=False)
    attended_classes = db.Column(db.Integer, nullable=False)
    
    __table_args__ = (
        db.UniqueConstraint('roll_no', 'semester_no', 'course_code', name='uq_attendance'),
    )
    
    @property
    def attendance_percent(self):
        if self.total_classes == 0:
            return 0.0
        return round((self.attended_classes / self.total_classes) * 100, 2)
