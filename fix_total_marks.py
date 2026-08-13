# fix_total_marks.py
from app import app, db, Course, Assignment

with app.app_context():
    print("\n🚀 FIXING TOTAL MARKS TO 100")
    print("="*60)
    
    # Get all courses
    courses = Course.query.all()
    
    updated = 0
    for course in courses:
        print(f"\n📚 Course: {course.title}")
        
        # Get all assignments for this course
        assignments = Assignment.query.filter_by(course_id=course.id).all()
        
        if assignments:
            print(f"  📝 Assignments: {len(assignments)}")
            for assignment in assignments:
                old_marks = assignment.total_marks
                assignment.total_marks = 100
                print(f"    ✅ {assignment.title}: {old_marks} → 100")
                updated += 1
        else:
            print(f"  ℹ️ No assignments found - creating default")
            # Create a default assignment if none exists
            from datetime import datetime, timedelta
            assignment = Assignment(
                course_id=course.id,
                trainer_id=course.trainer_id,
                title=f"Default Assignment - {course.title}",
                description="Default assignment with 100 marks",
                instructions="Submit your work",
                total_marks=100,
                passing_marks=40,
                deadline=datetime.now() + timedelta(days=30),
                status='active'
            )
            db.session.add(assignment)
            print(f"  ✅ Created default assignment with 100 marks")
            updated += 1
    
    db.session.commit()
    print("\n" + "="*60)
    print(f"✅ Updated {updated} assignments to 100 marks!")