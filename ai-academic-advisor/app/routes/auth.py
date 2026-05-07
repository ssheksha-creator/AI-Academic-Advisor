"""Authentication routes - Login with roll_no + password rule."""
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user
from app import db
from app.models import Student

bp = Blueprint('auth', __name__)


def validate_password(roll_no: str, password: str) -> bool:
    """Validate password using rule: roll_no + '#123'."""
    from flask import current_app
    expected = roll_no + current_app.config['DEFAULT_PASSWORD_SUFFIX']
    return password == expected


@bp.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.home'))
    return redirect(url_for('auth.login'))


@bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.home'))
    
    if request.method == 'POST':
        roll_no = request.form.get('roll_no', '').strip().upper()
        password = request.form.get('password', '')
        
        if not roll_no or not password:
            flash('Please enter both Roll Number and Password.', 'error')
            return render_template('login.html')
        
        # 1. Check if roll number exists in main academic dataset
        student = Student.query.filter_by(roll_no=roll_no).first()
        
        if not student:
            flash('Invalid Roll Number. Roll number not found in academic records.', 'error')
            return render_template('login.html')
        
        # 2. Validate password using rule: roll_no + "#123"
        if not validate_password(roll_no, password):
            flash('Invalid Password. Default format: RollNumber#123', 'error')
            return render_template('login.html')
        
        # 3. Allow access
        login_user(student)
        flash(f'Welcome back, {student.name}!', 'success')
        return redirect(url_for('dashboard.home'))
    
    return render_template('login.html')


@bp.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))
