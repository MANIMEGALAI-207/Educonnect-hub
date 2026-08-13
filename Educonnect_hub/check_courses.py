# check_courses.py
from app import app, db, Course

with app.app_context():
    print("\n📚 EXISTING COURSES")
    print("="*60)
    
    courses = Course.query.all()
    for course in courses:
        print(f"  ID: {course.id} - {course.title}")