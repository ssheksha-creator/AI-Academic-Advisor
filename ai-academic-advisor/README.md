# AI Academic Advisor Web Application

A web-based academic advisor application with AI-powered subject analysis. Students log in with their roll number and view semester-wise performance, subject details, attendance, and receive intelligent improvement suggestions.

## Features

- **Simplified Login**: Roll number + default password (RollNumber#123)
- **Academic Summary**: Semester-wise SGPA & CGPA (1–8)
- **Subject Details**: Course-wise marks, credits, grades
- **Attendance Tracking**: Subject-wise and overall semester attendance
- **AI Analysis**: Best/worst subject detection, improvement suggestions
- **ML Integration**: Backend model (`model.pkl`) for enhanced analysis (optional)

## Tech Stack

- **Backend**: Python, Flask
- **Database**: SQLite (dev) / PostgreSQL or MySQL (production)
- **ML** (optional): scikit-learn, numpy, pandas — install via `requirements-ml.txt` on Python 3.11/3.12

## Setup

### 1. Create virtual environment (recommended)

```bash
cd ai-academic-advisor
python -m venv venv
venv\Scripts\activate   # Windows
# or: source venv/bin/activate   # Linux/Mac
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Train ML model (optional, for dynamic suggestions)

On **Python 3.11 or 3.12** (scikit-learn has no pre-built wheel for 3.14):

```bash
pip install -r requirements-ml.txt
python init_db.py   # seed data first
python ml/train_model.py
```

The model learns from your database (or synthetic data) to:
- Predict which subjects need improvement (risk scoring)
- Estimate grade improvement potential from attendance
- Generate **dynamic, data-driven suggestions** instead of static rules

The app runs without ML; rule-based suggestions are used as fallback.

### 4. Initialize database with demo data

```bash
python init_db.py
```

### 5. Run the application

```bash
python run.py
```

Open [http://localhost:5000](http://localhost:5000) in your browser.

## Demo Login Credentials

| Roll Number | Password      |
|-------------|---------------|
| 21CSE101    | 21CSE101#123  |
| 22ECE205    | 22ECE205#123  |

## Project Structure

```
ai-academic-advisor/
├── app/
│   ├── __init__.py      # Flask app factory
│   ├── models.py        # Student, Subject, Attendance
│   ├── ai_analysis.py   # AI subject analysis logic
│   ├── routes/          # Auth & dashboard routes
│   └── templates/       # HTML templates
├── ml/
│   ├── train_model.py   # ML model training
│   └── model.pkl        # Trained model (after training)
├── config.py
├── init_db.py           # Seed demo data
├── run.py               # Entry point
└── requirements.txt
```

## AI Analysis Rules

- **Performance Score** = Grade Point × Credits
- Ranks subjects, detects lowest grade, evaluates attendance impact
- Generates suggestions based on grades and attendance

## Future Scope

- Password change feature
- CGPA prediction via ML
- Switch to PostgreSQL/MySQL for production
