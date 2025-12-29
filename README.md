# Student Result & GPA Manager

A comprehensive web application for managing student academic records, calculating GPAs, and generating transcripts. Built with Flask, SQLite, and Bootstrap.

## 🎯 Project Overview

The Student Result & GPA Manager is a full-stack web application designed to help educational institutions and students track academic performance. The system allows administrators to manage students, courses, and grades while automatically calculating GPAs and generating professional transcripts.

### Key Features

- ✅ **Student Management**: Add, view, and delete student records
- ✅ **Course Management**: Manage courses with credit hours
- ✅ **Grade Entry**: Record grades for students in different courses
- ✅ **Automatic GPA Calculation**: Real-time GPA computation based on weighted grades
- ✅ **Transcript View**: Beautiful transcript-style summary display
- ✅ **Export Functionality**: Export transcripts as PDF or CSV files

## 🛠️ Tech Stack

### Backend
- **Python 3.8+**: Core programming language
- **Flask 3.0.0**: Web framework for API development
- **Flask-CORS 4.0.0**: Cross-origin resource sharing support
- **SQLite**: Lightweight, file-based database
- **fpdf2 2.7.6**: PDF generation library

### Frontend
- **HTML5**: Markup language
- **Bootstrap 5.3.0**: Responsive CSS framework
- **Bootstrap Icons**: Icon library
- **Vanilla JavaScript**: Client-side interactivity

### Database
- **SQLite**: Relational database with three main tables:
  - `students`: Student information
  - `courses`: Course details with credit hours
  - `grades`: Relationship between students and courses with grades

## 📁 Project Structure

```
student-gpa-manager/
├── backend/
│   └── app.py                 # Flask application with all API endpoints
├── database/
│   ├── schema.sql             # Database schema definition
│   └── gpa_manager.db         # SQLite database (auto-generated)
├── frontend/
│   └── index.html             # Single-page web application
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

## 🚀 How to Run Locally

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Ensure Python is installed**
   - If installed via Cursor extension, restart Cursor and open a new terminal
   - Or download from https://www.python.org/downloads/
   - Make sure Python is accessible via `python` or `py` command

2. **Navigate to project directory**
   ```bash
   cd student-gpa-manager
   ```

3. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   Or use:
   ```bash
   python -m pip install -r requirements.txt
   ```

5. **Initialize the database**
   The database will be automatically created when you first run the application.

6. **Run the Flask application**
   ```bash
   cd backend
   python app.py
   ```
   
   **Alternative**: Use the provided scripts:
   - Windows PowerShell: `.\run.ps1`
   - Windows Command Prompt: `run.bat`

7. **Access the application**
   Open your web browser and navigate to:
   ```
   http://localhost:5000
   ```

### Troubleshooting

**Python not found?**
- Close and reopen Cursor completely
- Open a new terminal window in Cursor
- Verify Python is in PATH: `python --version` or `py --version`
- If installed via Cursor extension, you may need to restart Cursor for PATH to update

### Usage Guide

1. **Add Students**: Fill in the student form with Student ID, First Name, Last Name, and Email (optional)

2. **Add Courses**: Enter Course Code (e.g., CS101), Course Name, and Credit Hours

3. **Enter Grades**: 
   - Select a student from the dropdown
   - Select a course
   - Choose a grade (A+ to F)
   - Optionally add Semester and Academic Year
   - Click "Add Grade"

4. **View Transcript**: 
   - Select a student from the transcript dropdown
   - Click "View Transcript" to see their academic summary with calculated GPA
   - Use "Export CSV" or "Export PDF" to download the transcript

## 📊 GPA Calculation

The system uses a standard 4.0 scale:

| Grade | Points |
|-------|--------|
| A+    | 4.0    |
| A     | 4.0    |
| A-    | 3.7    |
| B+    | 3.3    |
| B     | 3.0    |
| B-    | 2.7    |
| C+    | 2.3    |
| C     | 2.0    |
| C-    | 1.7    |
| D+    | 1.3    |
| D     | 1.0    |
| F     | 0.0    |

**GPA Formula**: 
```
GPA = Σ(Grade Points × Credit Hours) / Σ(Credit Hours)
```

## 🔌 API Endpoints

### Students
- `GET /api/students` - Get all students
- `POST /api/students` - Add a new student
- `DELETE /api/students/<id>` - Delete a student

### Courses
- `GET /api/courses` - Get all courses
- `POST /api/courses` - Add a new course
- `DELETE /api/courses/<id>` - Delete a course

### Grades
- `GET /api/grades` - Get all grades
- `POST /api/grades` - Add a new grade
- `DELETE /api/grades/<id>` - Delete a grade
- `GET /api/grades/student/<id>` - Get transcript for a student

### Exports
- `GET /api/export/csv/student/<id>` - Export student transcript as CSV
- `GET /api/export/pdf/student/<id>` - Export student transcript as PDF

## 📸 Screenshots

### Main Dashboard
The main interface provides easy access to all features with a clean, modern design.

![Dashboard Screenshot](screenshots/dashboard.png)
*Main dashboard showing student, course, and grade management sections*

### Transcript View
View detailed academic transcripts with calculated GPA and grade breakdown.

![Transcript Screenshot](screenshots/transcript.png)
*Student transcript showing courses, grades, and calculated GPA*

### Export Options
Export transcripts in multiple formats for official use.

![Export Screenshot](screenshots/export.png)
*Export options for PDF and CSV formats*

*Note: Add your own screenshots to the `screenshots/` folder after running the application.*

## 🎓 What Problem It Solves

### For Educational Institutions
- **Streamlined Record Keeping**: Centralized system for managing student academic records
- **Automated Calculations**: Eliminates manual GPA calculation errors
- **Official Documentation**: Generate professional transcripts for students
- **Data Integrity**: Relational database ensures data consistency

### For Students
- **Transparency**: Easy access to academic performance
- **Portable Records**: Export transcripts for applications and transfers
- **Progress Tracking**: Monitor GPA changes as new grades are added

### For Developers/CS Students
This project demonstrates:
- **Full-Stack Development**: Backend API + Frontend UI
- **Database Design**: Relational schema with foreign keys and constraints
- **CRUD Operations**: Create, Read, Update, Delete functionality
- **RESTful API Design**: Clean, standardized endpoints
- **Data Export**: File generation (PDF, CSV)
- **Real-World Application**: Practical solution to a common problem

## 🔒 Data Management

- **Student ID**: Must be unique
- **Course Code**: Must be unique
- **Grade Constraints**: Only valid letter grades (A+ to F) are accepted
- **Cascade Deletion**: Deleting a student removes all their grades
- **Data Validation**: Server-side validation ensures data integrity

## 🚧 Future Enhancements

Potential features for future development:
- CSV import functionality for bulk data entry
- User authentication and role-based access
- Semester-wise GPA tracking
- Grade distribution analytics
- Email transcript delivery
- Multi-institution support

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or suggestions, please open an issue in the repository.

---

**Built with ❤️ using Flask and Bootstrap**

