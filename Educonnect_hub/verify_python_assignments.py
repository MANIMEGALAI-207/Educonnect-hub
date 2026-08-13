# verify_python_assignments.py
from app import app, db, Assignment, Course

with app.app_context():
    print("\n📊 VERIFYING PYTHON ASSIGNMENTS")
    print("="*60)
    
    course = Course.query.filter_by(title='Python').first()
    if not course:
        print("❌ Python course not found!")
        exit()
    
    assignments = Assignment.query.filter_by(course_id=course.id).all()
    print(f"\n📚 Python: {len(assignments)} assignments")
    for i, a in enumerate(assignments, 1):
        print(f"  {i}. {a.title}")
        print(f"     Deadline: {a.deadline.strftime('%Y-%m-%d')}")
        print(f"     Total Marks: {a.total_marks}")
        print()
    
    print(f"✅ Total: {len(assignments)} assignments")