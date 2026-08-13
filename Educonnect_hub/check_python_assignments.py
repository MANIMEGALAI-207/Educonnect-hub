# check_python_assignments.py
from app import app, db, Assignment, Course

with app.app_context():
    print("\n📊 CHECKING PYTHON ASSIGNMENTS")
    print("="*60)
    
    course = Course.query.filter_by(title='Python').first()
    if not course:
        print("❌ Python course not found!")
        exit()
    
    assignments = Assignment.query.filter_by(course_id=course.id).all()
    print(f"\n📚 Python: {len(assignments)} assignments")
    for a in assignments:
        print(f"    📝 {a.title}")