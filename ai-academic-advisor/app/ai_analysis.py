"""
AI Academic Analysis Module
Provides subject-level performance insights for a semester.
"""

def grade_to_points(grade):
    """Convert letter grades to grade points."""
    
    grade_map = {
        "O": 10,
        "A+": 9,
        "A": 8,
        "B+": 7,
        "B": 6,
        "C": 5,
        "P": 4,
        "F": 0
    }

    return grade_map.get(grade.upper(), 0)


def calculate_performance_score(subject, attendance_pct):
    """
    Calculate a performance score using
    grade points, attendance, and credits.
    """

    grade_point = grade_to_points(subject.grade)

    score = (
        grade_point * 5
        + attendance_pct * 0.3
        + subject.credits * 2
    )

    return round(score, 2), grade_point


def run_semester_analysis(student, sem_no, subjects, attendance_records):
    """
    Analyze semester performance and return AI insights.
    """

    if not subjects:
        return {
            "best_course": None,
            "weak_course": None,
            "suggestions": []
        }

    attendance_lookup = {
        a.course_code: a.attendance_percent
        for a in attendance_records
    }

    performance_data = []

    for sub in subjects:

        attendance_pct = attendance_lookup.get(sub.course_code, 0)

        score, grade_point = calculate_performance_score(sub, attendance_pct)

        performance_data.append({
            "subject": sub,
            "grade_point": grade_point,
            "attendance_pct": attendance_pct,
            "score": score
        })

    # Sort subjects by performance score
    performance_data.sort(key=lambda x: x["score"], reverse=True)

    best_course = performance_data[0]
    weak_course = performance_data[-1]

    suggestions = []

    # Attendance improvement suggestion
    if weak_course["attendance_pct"] < 75:

        suggestions.append(
            f"Increase attendance in {weak_course['subject'].course_name} "
            f"from {weak_course['attendance_pct']}% to at least 85%."
        )

    # Grade improvement suggestion
    if weak_course["grade_point"] <= 5:

        suggestions.append(
            f"Focus on strengthening fundamentals in "
            f"{weak_course['subject'].course_name}."
        )

    # Strategy transfer suggestion
    suggestions.append(
        f"Apply study strategies used in "
        f"{best_course['subject'].course_name} to weaker subjects."
    )

    return {
        "best_course": best_course,
        "weak_course": weak_course,
        "suggestions": suggestions
    }