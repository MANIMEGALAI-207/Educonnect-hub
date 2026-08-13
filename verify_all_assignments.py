# verify_all_assignments.py
from app import app, db, Assignment, Course

with app.app_context():
    print("\n📊 ALL ASSIGNMENTS SUMMARY")
    print("="*60)
    
    courses = Course.query.all()
    total_assignments = 0
    
    for course in courses:
        assignments = Assignment.query.filter_by(course_id=course.id).all()
        count = len(assignments)
        total_assignments += count
        print(f"\n📚 {course.title}: {count} assignments")
        for assignment in assignments:
            print(f"    📝 {assignment.title}")
    
    print("\n" + "="*60)
    print(f"📊 Total Assignments: {total_assignments}")