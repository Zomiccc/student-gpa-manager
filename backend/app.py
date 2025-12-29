"""
Student Result & GPA Manager
Flask backend application
"""

from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
import sqlite3
import csv
import io
from datetime import datetime
from fpdf import FPDF
import os

app = Flask(__name__, static_folder='../frontend')
CORS(app)

# Database configuration
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'gpa_manager.db')

def init_db():
    """Initialize database with schema"""
    schema_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'schema.sql')
    conn = sqlite3.connect(DB_PATH)
    with open(schema_path, 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def grade_to_points(grade):
    """Convert letter grade to GPA points"""
    grade_points = {
        'A+': 4.0, 'A': 4.0, 'A-': 3.7,
        'B+': 3.3, 'B': 3.0, 'B-': 2.7,
        'C+': 2.3, 'C': 2.0, 'C-': 1.7,
        'D+': 1.3, 'D': 1.0, 'F': 0.0
    }
    return grade_points.get(grade, 0.0)

# Initialize database on startup
if not os.path.exists(DB_PATH):
    init_db()

# ============ ROUTES ============

@app.route('/')
def index():
    """Serve main page"""
    return send_from_directory(os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend'), 'index.html')

# ============ STUDENT ROUTES ============

@app.route('/api/students', methods=['GET'])
def get_students():
    """Get all students"""
    conn = get_db_connection()
    students = conn.execute('SELECT * FROM students ORDER BY last_name, first_name').fetchall()
    conn.close()
    return jsonify([dict(row) for row in students])

@app.route('/api/students', methods=['POST'])
def add_student():
    """Add a new student"""
    data = request.json
    try:
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO students (student_id, first_name, last_name, email) VALUES (?, ?, ?, ?)',
            (data['student_id'], data['first_name'], data['last_name'], data.get('email', ''))
        )
        conn.commit()
        student_id = conn.lastrowid
        conn.close()
        return jsonify({'success': True, 'id': student_id}), 201
    except sqlite3.IntegrityError:
        return jsonify({'success': False, 'error': 'Student ID already exists'}), 400

@app.route('/api/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    """Delete a student"""
    conn = get_db_connection()
    conn.execute('DELETE FROM students WHERE id = ?', (student_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

# ============ COURSE ROUTES ============

@app.route('/api/courses', methods=['GET'])
def get_courses():
    """Get all courses"""
    conn = get_db_connection()
    courses = conn.execute('SELECT * FROM courses ORDER BY course_code').fetchall()
    conn.close()
    return jsonify([dict(row) for row in courses])

@app.route('/api/courses', methods=['POST'])
def add_course():
    """Add a new course"""
    data = request.json
    try:
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO courses (course_code, course_name, credit_hours) VALUES (?, ?, ?)',
            (data['course_code'], data['course_name'], data['credit_hours'])
        )
        conn.commit()
        course_id = conn.lastrowid
        conn.close()
        return jsonify({'success': True, 'id': course_id}), 201
    except sqlite3.IntegrityError:
        return jsonify({'success': False, 'error': 'Course code already exists'}), 400

@app.route('/api/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    """Delete a course"""
    conn = get_db_connection()
    conn.execute('DELETE FROM courses WHERE id = ?', (course_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

# ============ GRADE ROUTES ============

@app.route('/api/grades', methods=['GET'])
def get_grades():
    """Get all grades with student and course details"""
    conn = get_db_connection()
    grades = conn.execute('''
        SELECT g.*, 
               s.student_id as student_code, s.first_name, s.last_name,
               c.course_code, c.course_name, c.credit_hours
        FROM grades g
        JOIN students s ON g.student_id = s.id
        JOIN courses c ON g.course_id = c.id
        ORDER BY s.last_name, s.first_name, g.academic_year, g.semester
    ''').fetchall()
    conn.close()
    return jsonify([dict(row) for row in grades])

@app.route('/api/grades', methods=['POST'])
def add_grade():
    """Add a new grade"""
    data = request.json
    try:
        conn = get_db_connection()
        conn.execute(
            '''INSERT INTO grades (student_id, course_id, grade, semester, academic_year) 
               VALUES (?, ?, ?, ?, ?)''',
            (data['student_id'], data['course_id'], data['grade'], 
             data.get('semester', ''), data.get('academic_year', ''))
        )
        conn.commit()
        grade_id = conn.lastrowid
        conn.close()
        return jsonify({'success': True, 'id': grade_id}), 201
    except sqlite3.IntegrityError:
        return jsonify({'success': False, 'error': 'Grade already exists for this student, course, semester, and year'}), 400

@app.route('/api/grades/<int:grade_id>', methods=['DELETE'])
def delete_grade(grade_id):
    """Delete a grade"""
    conn = get_db_connection()
    conn.execute('DELETE FROM grades WHERE id = ?', (grade_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/api/grades/student/<int:student_id>', methods=['GET'])
def get_student_grades(student_id):
    """Get all grades for a specific student with GPA calculation"""
    conn = get_db_connection()
    grades = conn.execute('''
        SELECT g.*, 
               c.course_code, c.course_name, c.credit_hours
        FROM grades g
        JOIN courses c ON g.course_id = c.id
        WHERE g.student_id = ?
        ORDER BY g.academic_year, g.semester, c.course_code
    ''', (student_id,)).fetchall()
    
    # Calculate GPA
    total_points = 0
    total_credits = 0
    
    grade_list = []
    for row in grades:
        grade_dict = dict(row)
        points = grade_to_points(grade_dict['grade'])
        credits = grade_dict['credit_hours']
        total_points += points * credits
        total_credits += credits
        grade_dict['points'] = points
        grade_list.append(grade_dict)
    
    gpa = (total_points / total_credits) if total_credits > 0 else 0.0
    
    # Get student info
    student = conn.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
    conn.close()
    
    return jsonify({
        'student': dict(student) if student else None,
        'grades': grade_list,
        'gpa': round(gpa, 2),
        'total_credits': total_credits
    })

# ============ EXPORT ROUTES ============

@app.route('/api/export/csv/student/<int:student_id>')
def export_student_csv(student_id):
    """Export student transcript as CSV"""
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
    grades = conn.execute('''
        SELECT g.*, 
               c.course_code, c.course_name, c.credit_hours
        FROM grades g
        JOIN courses c ON g.course_id = c.id
        WHERE g.student_id = ?
        ORDER BY g.academic_year, g.semester, c.course_code
    ''', (student_id,)).fetchall()
    
    # Calculate GPA
    total_points = 0
    total_credits = 0
    for row in grades:
        points = grade_to_points(row['grade'])
        credits = row['credit_hours']
        total_points += points * credits
        total_credits += credits
    gpa = (total_points / total_credits) if total_credits > 0 else 0.0
    conn.close()
    
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Header
    writer.writerow(['Student Transcript'])
    writer.writerow(['Student ID:', student['student_id']])
    writer.writerow(['Name:', f"{student['first_name']} {student['last_name']}"])
    writer.writerow(['Email:', student['email'] or 'N/A'])
    writer.writerow(['GPA:', f"{gpa:.2f}"])
    writer.writerow(['Total Credits:', total_credits])
    writer.writerow([])
    
    # Grades
    writer.writerow(['Course Code', 'Course Name', 'Credit Hours', 'Grade', 'Points', 'Semester', 'Academic Year'])
    for row in grades:
        points = grade_to_points(row['grade'])
        writer.writerow([
            row['course_code'],
            row['course_name'],
            row['credit_hours'],
            row['grade'],
            points,
            row['semester'] or 'N/A',
            row['academic_year'] or 'N/A'
        ])
    
    output.seek(0)
    filename = f"transcript_{student['student_id']}_{datetime.now().strftime('%Y%m%d')}.csv"
    return send_file(
        io.BytesIO(output.getvalue().encode()),
        mimetype='text/csv',
        as_attachment=True,
        download_name=filename
    )

@app.route('/api/export/pdf/student/<int:student_id>')
def export_student_pdf(student_id):
    """Export student transcript as PDF"""
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
    grades = conn.execute('''
        SELECT g.*, 
               c.course_code, c.course_name, c.credit_hours
        FROM grades g
        JOIN courses c ON g.course_id = c.id
        WHERE g.student_id = ?
        ORDER BY g.academic_year, g.semester, c.course_code
    ''', (student_id,)).fetchall()
    
    # Calculate GPA
    total_points = 0
    total_credits = 0
    for row in grades:
        points = grade_to_points(row['grade'])
        credits = row['credit_hours']
        total_points += points * credits
        total_credits += credits
    gpa = (total_points / total_credits) if total_credits > 0 else 0.0
    conn.close()
    
    # Create PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Student Transcript", 0, 1, "C")
    pdf.ln(5)
    
    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 8, f"Student ID: {student['student_id']}", 0, 1)
    pdf.cell(0, 8, f"Name: {student['first_name']} {student['last_name']}", 0, 1)
    if student['email']:
        pdf.cell(0, 8, f"Email: {student['email']}", 0, 1)
    pdf.cell(0, 8, f"GPA: {gpa:.2f}", 0, 1)
    pdf.cell(0, 8, f"Total Credits: {total_credits}", 0, 1)
    pdf.ln(5)
    
    # Table header
    pdf.set_font("Arial", "B", 10)
    pdf.cell(40, 8, "Course Code", 1)
    pdf.cell(60, 8, "Course Name", 1)
    pdf.cell(20, 8, "Credits", 1)
    pdf.cell(20, 8, "Grade", 1)
    pdf.cell(20, 8, "Points", 1)
    pdf.cell(0, 8, "Semester", 1, 1)
    
    # Table rows
    pdf.set_font("Arial", "", 9)
    for row in grades:
        points = grade_to_points(row['grade'])
        pdf.cell(40, 8, row['course_code'], 1)
        pdf.cell(60, 8, row['course_name'][:30], 1)
        pdf.cell(20, 8, str(row['credit_hours']), 1)
        pdf.cell(20, 8, row['grade'], 1)
        pdf.cell(20, 8, str(points), 1)
        pdf.cell(0, 8, (row['semester'] or 'N/A') + ' ' + (row['academic_year'] or ''), 1, 1)
    
    filename = f"transcript_{student['student_id']}_{datetime.now().strftime('%Y%m%d')}.pdf"
    pdf_output = io.BytesIO()
    pdf.output(pdf_output)
    pdf_output.seek(0)
    
    return send_file(
        pdf_output,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=filename
    )

if __name__ == '__main__':
    app.run(debug=True, port=5000)

