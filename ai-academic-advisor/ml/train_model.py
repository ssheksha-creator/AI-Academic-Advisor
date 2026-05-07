"""
Train ML models for accurate academic analysis and dynamic suggestions.
- Risk model: predicts which subjects need improvement (learns from grade + attendance patterns)
- Grade predictor: estimates grade improvement potential from attendance
Uses DB data if available, else synthetic data with realistic correlations.

Requires: pip install -r requirements-ml.txt (Python 3.11 or 3.12)
"""
import os
import sys

try:
    import pickle
    import numpy as np
    from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
    from sklearn.model_selection import train_test_split
except ImportError:
    print("ML dependencies not installed. Install with: pip install -r requirements-ml.txt", file=sys.stderr)
    print("Use Python 3.11 or 3.12 for pre-built scikit-learn wheels.", file=sys.stderr)
    sys.exit(1)

GRADE_POINTS = {'O': 10, 'A+': 9, 'A': 8, 'B+': 7, 'B': 6, 'C': 5, 'D': 4, 'F': 0}


def load_training_data_from_db():
    """Load subject + attendance data from database for training."""
    try:
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        from app import create_app, db
        from app.models import Subject, Attendance

        app = create_app()
        with app.app_context():
            subjects = Subject.query.all()
            if len(subjects) < 20:
                return None
            attendance_map = {}
            for a in Attendance.query.all():
                key = (a.roll_no, a.semester_no, a.course_code)
                attendance_map[key] = (a.total_classes, a.attended_classes)

            X_risk, X_grade, y_risk, y_grade = [], [], [], []
            for s in subjects:
                key = (s.roll_no, s.semester_no, s.course_code)
                total, attended = attendance_map.get(key, (50, 40))
                att_pct = (attended / total * 100) if total > 0 else 80
                gp = GRADE_POINTS.get(s.grade.upper() if s.grade else 'F', 0)
                X_risk.append([gp, att_pct, s.credits, s.semester_no, s.internal_marks, s.external_marks])
                X_grade.append([att_pct, s.credits, s.semester_no, s.internal_marks, s.external_marks])
                y_risk.append(1 if gp <= 5 or att_pct < 75 else 0)
                y_grade.append(gp)
            return np.array(X_risk), np.array(X_grade), np.array(y_risk), np.array(y_grade)
    except Exception as e:
        print(f"Could not load from DB: {e}", file=sys.stderr)
        return None


def generate_synthetic_data(n=800):
    """Generate synthetic data with realistic correlations: low attendance -> low grade."""
    np.random.seed(42)
    X_risk_list, X_grade_list, y_risk_list, y_grade_list = [], [], [], []
    for _ in range(n):
        att_pct = np.random.uniform(50, 100)
        credits = np.random.choice([1, 2, 3, 4], p=[0.15, 0.25, 0.35, 0.25])
        sem = np.random.randint(1, 9)
        # Strong correlation: low attendance -> lower grade
        base_gp = 4 + (att_pct - 50) / 50 * 5  # 50% att -> ~4, 100% -> ~9
        noise = np.random.normal(0, 1.2)
        gp_raw = base_gp + noise
        gp = max(0, min(10, round(gp_raw)))
        internal = 20 + gp * 2 + np.random.normal(0, 3)
        external = 35 + gp * 5 + np.random.normal(0, 8)
        internal = max(0, min(50, internal))
        external = max(0, min(100, external))
        X_risk_list.append([gp, att_pct, credits, sem, internal, external])
        X_grade_list.append([att_pct, credits, sem, internal, external])
        y_risk_list.append(1 if gp <= 5 or att_pct < 75 else 0)
        y_grade_list.append(gp)
    return (np.array(X_risk_list), np.array(X_grade_list),
            np.array(y_risk_list), np.array(y_grade_list))


def train_models():
    """Train risk classifier and grade predictor, save model bundle."""
    data = load_training_data_from_db()
    if data is None:
        print("Using synthetic training data (run init_db.py first for DB-based training)")
        X_risk, X_grade, y_risk, y_grade = generate_synthetic_data(800)
    else:
        X_risk, X_grade, y_risk, y_grade = data
        print(f"Training on {len(X_risk)} records from database")

    Xr_train, Xr_test, yr_train, yr_test = train_test_split(X_risk, y_risk, test_size=0.2, random_state=42)
    Xg_train, Xg_test, yg_train, yg_test = train_test_split(X_grade, y_grade, test_size=0.2, random_state=42)

    # Risk classifier: [gp, att, credits, sem, internal, external] -> needs_improvement
    risk_model = RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42)
    risk_model.fit(Xr_train, yr_train)
    acc = risk_model.score(Xr_test, yr_test)
    print(f"Risk model accuracy: {acc:.2%}")

    # Grade predictor: [att, credits, sem, internal, external] -> grade (no current grade; for "if att=85%")
    grade_model = GradientBoostingRegressor(n_estimators=80, max_depth=4, random_state=42)
    grade_model.fit(Xg_train, yg_train)
    mae = np.mean(np.abs(grade_model.predict(Xg_test) - yg_test))
    print(f"Grade predictor MAE: {mae:.2f}")

    bundle = {
        'risk_model': risk_model,
        'grade_model': grade_model,
        'grade_points': GRADE_POINTS,
        'risk_features': ['grade_point', 'attendance_pct', 'credits', 'semester_no', 'internal_marks', 'external_marks'],
        'grade_features': ['attendance_pct', 'credits', 'semester_no', 'internal_marks', 'external_marks'],
    }

    ml_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(ml_dir, 'model.pkl')
    with open(model_path, 'wb') as f:
        pickle.dump(bundle, f)
    print(f"Model bundle saved to {model_path}")
    return bundle


if __name__ == '__main__':
    train_models()
