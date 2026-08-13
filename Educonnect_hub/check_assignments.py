# check_assignments.py
from app import app, db, Assignment, Course

with app.app_context():
    print("\n📊 CHECKING ASSIGNMENTS")
    print("="*60)
    
    # Check Java assignments
    java_course = Course.query.filter_by(title='Java').first()
    if java_course:
        assignments = Assignment.query.filter_by(course_id=java_course.id).all()
        print(f"\n📚 Java: {len(assignments)} assignments")
        for a in assignments:
            print(f"    📝 {a.title}")
    else:
        print("\n❌ Java course not found!")
    
    # Check ML assignments
    ml_course = Course.query.filter_by(title='Machine Learning').first()
    if ml_course:
        assignments = Assignment.query.filter_by(course_id=ml_course.id).all()
        print(f"\n📚 Machine Learning: {len(assignments)} assignments")
        for a in assignments:
            print(f"    📝 {a.title}")
    else:
        print("\n❌ Machine Learning course not found!")