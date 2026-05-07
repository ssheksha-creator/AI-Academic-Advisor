"""Dashboard routes - Academic summary, semester details, AI analysis."""
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models import Student, Subject, Attendance
from app.ai_analysis import run_semester_analysis

bp = Blueprint('dashboard', __name__)


def get_semester_list(student):
    """Build semester list with SGPA/CGPA for student."""
    semesters = []
    for i in range(1, 9):
        sgpa, cgpa = student.get_semester_data(i)
        if sgpa > 0 or cgpa > 0:
            semesters.append({
                'no': i,
                'sgpa': sgpa,
                'cgpa': cgpa
            })
    return semesters


@bp.route('/')
@login_required
def home():
    """Academic Summary View - Semester list with SGPA/CGPA."""
    semesters = get_semester_list(current_user)
    return render_template('dashboard.html', semesters=semesters, selected_sem=None)


@bp.route('/semester/<int:sem_no>')
@login_required
def semester_detail(sem_no):
    """Semester detail view with subjects, attendance, and AI analysis."""
    if sem_no < 1 or sem_no > 8:
        flash('Invalid semester number.', 'error')
        return redirect(url_for('dashboard.home'))
    
    student = current_user
    sgpa, cgpa = student.get_semester_data(sem_no)
    
    # Fetch subject details
    subjects = Subject.query.filter_by(
        roll_no=student.roll_no,
        semester_no=sem_no
    ).order_by(Subject.course_code).all()
    
    # Fetch attendance
    attendance_records = Attendance.query.filter_by(
        roll_no=student.roll_no,
        semester_no=sem_no
    ).all()
    
    # Build attendance lookup by course_code
    attendance_by_course = {a.course_code: a for a in attendance_records}
    
    # Calculate overall semester attendance
    total_classes = sum(a.total_classes for a in attendance_records)
    attended_total = sum(a.attended_classes for a in attendance_records)
    overall_attendance = round((attended_total / total_classes) * 100, 2) if total_classes > 0 else 0.0
    
    # Run AI Subject-Level Analysis
    ai_analysis = run_semester_analysis(student, sem_no, subjects, attendance_records)
    
    semesters = get_semester_list(student)
    
    return render_template(
        'dashboard.html',
        semesters=semesters,
        selected_sem=sem_no,
        sgpa=sgpa,
        cgpa=cgpa,
        subjects=subjects,
        attendance_by_course=attendance_by_course,
        overall_attendance=overall_attendance,
        ai_analysis=ai_analysis
    )
