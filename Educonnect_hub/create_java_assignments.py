# create_java_assignments.py
from app import app, db, Assignment, Course, User
from datetime import datetime, timedelta

with app.app_context():
    print("\n🚀 CREATING JAVA ASSIGNMENTS")
    print("="*60)
    
    # Find Java course
    course = Course.query.filter_by(title='Java').first()
    if not course:
        print("❌ Java course not found!")
        exit()
    
    print(f"✅ Found course: {course.title} (ID: {course.id})")
    
    # Find trainer (Abirami)
    trainer = User.query.filter_by(name='Abirami', role='trainer').first()
    if not trainer:
        print("❌ Trainer Abirami not found!")
        exit()
    
    # Check existing assignments
    existing = Assignment.query.filter_by(course_id=course.id).count()
    if existing > 0:
        print(f"ℹ️ {existing} assignments already exist for Java")
        # Optional: Delete existing and recreate
        # Assignment.query.filter_by(course_id=course.id).delete()
        # db.session.commit()
    
    # Create assignments
    assignments_data = [
        ("Java Assignment 1: Basics", "Basic Java programming concepts", 7),
        ("Java Assignment 2: OOP", "Object Oriented Programming in Java", 14),
        ("Java Assignment 3: Collections", "Java Collections Framework", 21),
        ("Java Assignment 4: Exception Handling", "Exception handling in Java", 28),
        ("Java Assignment 5: File I/O", "File Input/Output in Java", 35)
    ]
    
    created = 0
    for title, desc, days in assignments_data:
        # Check if already exists
        existing_assignment = Assignment.query.filter_by(
            course_id=course.id,
            title=title
        ).first()
        
        if existing_assignment:
            print(f"  ℹ️ Already exists: {title}")
            continue
        
        assignment = Assignment(
            course_id=course.id,
            trainer_id=trainer.id,
            title=title,
            description=desc,
            instructions="Submit your work before the deadline.",
            total_marks=100,
            passing_marks=40,
            deadline=datetime.now() + timedelta(days=days),
            status='active'
        )
        db.session.add(assignment)
        print(f"  ✅ Created: {title}")
        created += 1
    
    db.session.commit()
    print(f"\n✅ Created {created} new Java assignments!")