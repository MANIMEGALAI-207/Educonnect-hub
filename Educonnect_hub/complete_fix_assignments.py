# complete_fix_assignments.py
from app import app, db, Assignment, Course, User, Enrollment, Batch
from datetime import datetime, timedelta

with app.app_context():
    print("\n🚀 COMPLETE FIX - ASSIGNMENTS")
    print("="*60)
    
    # Step 1: Create assignments for all courses
    courses = Course.query.all()
    if not courses:
        print("❌ No courses found!")
        exit()
    
    print(f"\n📚 Found {len(courses)} courses")
    
    assignment_titles = [
        "Assignment 1: Basics",
        "Assignment 2: Intermediate"
    ]
    
    created = 0
    for course in courses:
        existing = Assignment.query.filter_by(course_id=course.id).first()
        if existing:
            print(f"ℹ️ Assignments exist for: {course.title}")
            continue
        
        for i in range(2):
            assignment = Assignment(
                course_id=course.id,
                trainer_id=course.trainer_id,
                title=f"{assignment_titles[i]} - {course.title}",
                description=f"Complete this assignment for {course.title}",
                instructions="Submit your work before the deadline.",
                total_marks=100,
                passing_marks=40,
                deadline=datetime.now() + timedelta(days=7 * (i + 1)),
                status='active'
            )
            db.session.add(assignment)
            print(f"✅ Created: {assignment.title}")
            created += 1
    
    db.session.commit()
    print(f"\n✅ Created {created} new assignments!")
    
    # Step 2: Check total
    total = Assignment.query.count()
    print(f"\n📝 Total assignments in database: {total}")