"""Initialize database and seed demo data."""
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

os.makedirs(os.path.join(os.path.dirname(__file__), 'instance'), exist_ok=True)

from app import create_app, db
from app.models import Student, Subject, Attendance

app = create_app()

# Grade mapping for demo (including backlog/failed case)
GRADES = ['O', 'A+', 'A', 'B+', 'B', 'C', 'D', 'F']
COURSES_SEM4 = [
    ('CS401', 'Data Mining', 4),
    ('CS402', 'Compiler Design', 4),
    ('CS403', 'Computer Networks', 4),
    ('CS404', 'Operating Systems', 4),
    ('CS405', 'Software Engineering', 3),
    ('MA401', 'Probability & Statistics', 3),
]

def seed_database():
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Demo student 1 - 21CSE101 (CSE topper-ish, strong AI profile)
        s1 = Student(
            roll_no='21CSE101',
            name='Rahul Sharma',
            branch='CSE',
            specialization='AI & ML',
            sem1_sgpa=8.5, sem1_cgpa=8.5,
            sem2_sgpa=8.7, sem2_cgpa=8.6,
            sem3_sgpa=8.4, sem3_cgpa=8.53,
            sem4_sgpa=8.9, sem4_cgpa=8.63,
            sem5_sgpa=9.0, sem5_cgpa=8.7,
            sem6_sgpa=8.8, sem6_cgpa=8.72,
            sem7_sgpa=8.9, sem7_cgpa=8.75,
            sem8_sgpa=9.1, sem8_cgpa=8.82,
        )
        db.session.add(s1)

        # Demo student 2 - 22ECE205 (ECE, strong core subjects)
        s2 = Student(
            roll_no='22ECE205',
            name='Priya Patel',
            branch='ECE',
            specialization='VLSI',
            sem1_sgpa=9.2, sem1_cgpa=9.2,
            sem2_sgpa=9.0, sem2_cgpa=9.1,
            sem3_sgpa=8.8, sem3_cgpa=9.0,
            sem4_sgpa=8.5, sem4_cgpa=8.88,
        )
        db.session.add(s2)

        # Additional demo students for richer dataset
        extra_students = [
            # Balanced CSE student (full 8 semesters visible)
            Student(
                roll_no='21CSE102',
                name='Ananya Verma',
                branch='CSE',
                specialization='Data Science',
                sem1_sgpa=7.8, sem1_cgpa=7.8,
                sem2_sgpa=8.1, sem2_cgpa=7.95,
                sem3_sgpa=7.9, sem3_cgpa=7.93,
                sem4_sgpa=8.2, sem4_cgpa=8.0,
                sem5_sgpa=8.0, sem5_cgpa=8.0,
                sem6_sgpa=7.5, sem6_cgpa=7.9,   # slight dip (backlog semester)
                sem7_sgpa=8.3, sem7_cgpa=7.96,  # recovery
                sem8_sgpa=8.6, sem8_cgpa=8.05,
            ),
            # ECE student with slightly lower first year improving later
            Student(
                roll_no='21ECE210',
                name='Mohammed Imran',
                branch='ECE',
                specialization='Communication',
                sem1_sgpa=7.0, sem1_cgpa=7.0,
                sem2_sgpa=7.4, sem2_cgpa=7.2,
                sem3_sgpa=7.8, sem3_cgpa=7.4,
                sem4_sgpa=8.0, sem4_cgpa=7.55,
                sem5_sgpa=8.2, sem5_cgpa=7.68,
                sem6_sgpa=8.4, sem6_cgpa=7.81,
                sem7_sgpa=8.5, sem7_cgpa=7.93,
                sem8_sgpa=8.7, sem8_cgpa=8.05,
            ),
            # Mechanical student with attendance issues and a few backlogs
            Student(
                roll_no='21ME301',
                name='Sandeep Kumar',
                branch='ME',
                specialization='Manufacturing',
                sem1_sgpa=7.2, sem1_cgpa=7.2,
                sem2_sgpa=6.8, sem2_cgpa=7.0,
                sem3_sgpa=7.0, sem3_cgpa=7.0,
                sem4_sgpa=6.5, sem4_cgpa=6.9,
                sem5_sgpa=6.2, sem5_cgpa=6.9,   # backlog effect
                sem6_sgpa=6.8, sem6_cgpa=6.85,  # improvement
                sem7_sgpa=7.1, sem7_cgpa=6.9,
                sem8_sgpa=7.3, sem8_cgpa=6.95,
            ),
        ]
        db.session.add_all(extra_students)

        db.session.commit()

        # Get student IDs after commit
        s1 = Student.query.filter_by(roll_no='21CSE101').first()
        s2 = Student.query.filter_by(roll_no='22ECE205').first()
        extras = Student.query.filter(Student.roll_no.in_(
            ['21CSE102', '21ECE210', '21ME301']
        )).all()

        # Subjects for 21CSE101 - Semester 4 (mixed performance)
        subj_data_s4 = [
            ('CS401', 'Data Mining', 4, 45, 85, 'O'),
            ('CS402', 'Compiler Design', 4, 28, 52, 'C'),
            ('CS403', 'Computer Networks', 4, 42, 78, 'A'),
            ('CS404', 'Operating Systems', 4, 38, 72, 'B+'),
            ('CS405', 'Software Engineering', 3, 40, 75, 'A'),
            ('MA401', 'Probability & Statistics', 3, 44, 82, 'A+'),
        ]
        for code, name, cred, internal, external, grade in subj_data_s4:
            subj = Subject(
                student_id=s1.id, roll_no=s1.roll_no, semester_no=4,
                course_code=code, course_name=name, credits=cred,
                internal_marks=internal, external_marks=external, grade=grade
            )
            db.session.add(subj)

        # Attendance for 21CSE101 - Semester 4 (Compiler Design has low attendance)
        att_data_s4 = [
            ('CS401', 50, 48),
            ('CS402', 50, 32),  # Low attendance
            ('CS403', 50, 45),
            ('CS404', 50, 42),
            ('CS405', 40, 38),
            ('MA401', 40, 39),
        ]
        for code, total, attended in att_data_s4:
            att = Attendance(
                student_id=s1.id, roll_no=s1.roll_no, semester_no=4,
                course_code=code, total_classes=total, attended_classes=attended
            )
            db.session.add(att)

        # Add subjects for Sem 1-3 for s1 (simplified)
        for sem in [1, 2, 3]:
            for i in range(4):
                code = f'CS{sem}0{i+1}'
                grade = GRADES[min(i + sem - 1, 6)]
                subj = Subject(
                    student_id=s1.id, roll_no=s1.roll_no, semester_no=sem,
                    course_code=code, course_name=f'Course {i+1} (Sem{sem})',
                    credits=4, internal_marks=40, external_marks=75, grade=grade
                )
                db.session.add(subj)
                att = Attendance(
                    student_id=s1.id, roll_no=s1.roll_no, semester_no=sem,
                    course_code=code, total_classes=50, attended_classes=45
                )
                db.session.add(att)

        # Add subjects for 22ECE205 - Semester 4
        ece_courses = [
            ('EC401', 'Digital Signal Processing', 4, 42, 80, 'A'),
            ('EC402', 'VLSI Design', 4, 38, 70, 'B+'),
            ('EC403', 'Embedded Systems', 4, 45, 88, 'O'),
            ('EC404', 'Communication Engineering', 4, 40, 76, 'A'),
        ]
        for code, name, cred, internal, external, grade in ece_courses:
            subj = Subject(
                student_id=s2.id, roll_no=s2.roll_no, semester_no=4,
                course_code=code, course_name=name, credits=cred,
                internal_marks=internal, external_marks=external, grade=grade
            )
            db.session.add(subj)
            att = Attendance(
                student_id=s2.id, roll_no=s2.roll_no, semester_no=4,
                course_code=code, total_classes=50, attended_classes=48
            )
            db.session.add(att)

        # Generate generic subjects and attendance for extra students (Sem 1–8)
        for student in extras:
            # Decide prefix based on branch for more realism
            if student.branch == 'CSE':
                prefix = 'CS'
            elif student.branch == 'ECE':
                prefix = 'EC'
            else:
                prefix = 'ME'

            for sem in range(1, 9):
                sgpa, _ = student.get_semester_data(sem)
                if sgpa == 0:
                    continue  # skip semesters without SGPA

                # 4 subjects per semester
                for i in range(4):
                    course_code = f'{prefix}{sem}0{i+1}'
                    course_name = f'{student.branch} Core {i+1} (Sem{sem})'
                    credits = 4

                    # Default: vary grades slightly by index and semester
                    grade_index = max(0, min(len(GRADES) - 2, 2 + i - sem // 3))  # avoid 'F' by default
                    grade = GRADES[grade_index]

                    # Introduce explicit backlog/failed subjects for realism
                    # - 21CSE102: one backlog in Sem 6, subject 2
                    # - 21ECE210: one backlog in Sem 1, subject 3
                    # - 21ME301: backlogs in Sem 4 and 5, subject 2
                    if student.roll_no == '21CSE102' and sem == 6 and i == 1:
                        grade = 'F'
                    elif student.roll_no == '21ECE210' and sem == 1 and i == 2:
                        grade = 'F'
                    elif student.roll_no == '21ME301' and sem in (4, 5) and i == 1:
                        grade = 'F'

                    # Derive internal/external marks roughly consistent with grade
                    if grade == 'F':
                        base_external = 25
                        base_internal = 18
                    else:
                        base_external = 80 - grade_index * 4
                        base_internal = 40 - grade_index * 2

                    subj = Subject(
                        student_id=student.id,
                        roll_no=student.roll_no,
                        semester_no=sem,
                        course_code=course_code,
                        course_name=course_name,
                        credits=credits,
                        internal_marks=max(20, base_internal),
                        external_marks=max(35, base_external),
                        grade=grade,
                    )
                    db.session.add(subj)

                    # Attendance patterns:
                    # - ME student has one low-attendance subject each semester
                    # - Backlog subjects tend to have lower attendance
                    # - Others mostly good, with slight variation
                    total_classes = 50
                    if grade == 'F':
                        attended_classes = 28  # very low attendance for failed subject
                    elif student.branch == 'ME' and i == 2:
                        attended_classes = 30  # low attendance case
                    elif student.branch == 'ECE' and i == 1 and sem == 2:
                        attended_classes = 36
                    else:
                        attended_classes = 42 + (i % 3)  # ~84–90%

                    att = Attendance(
                        student_id=student.id,
                        roll_no=student.roll_no,
                        semester_no=sem,
                        course_code=course_code,
                        total_classes=total_classes,
                        attended_classes=attended_classes,
                    )
                    db.session.add(att)

        db.session.commit()
        print("Database seeded successfully with CSE course structure!")
        print("\nDemo login credentials:")
        print("  Roll: 21CSE101  |  Password: 21CSE101#123")
        print("  Roll: 22ECE205  |  Password: 22ECE205#123")
        print("  Roll: 21CSE102  |  Password: 21CSE102#123")
        print("  Roll: 21ECE210  |  Password: 21ECE210#123")
        print("  Roll: 21ME301   |  Password: 21ME301#123")


if __name__ == '__main__':
    seed_database()
