# create_python_assignments.py
from app import app, db, Assignment, Course, User
from datetime import datetime, timedelta

with app.app_context():
    print("\n🚀 CREATING 5 PYTHON ASSIGNMENTS")
    print("="*60)
    
    # Find Python course
    course = Course.query.filter_by(title='Python').first()
    if not course:
        print("❌ Python course not found!")
        exit()
    
    print(f"✅ Found course: {course.title} (ID: {course.id})")
    
    # Find trainer (Madhumitha)
    trainer = User.query.filter_by(name='Madhumitha', role='trainer').first()
    if not trainer:
        print("❌ Trainer Madhumitha not found!")
        exit()
    
    # Delete existing Python assignments (if you want fresh)
    existing = Assignment.query.filter_by(course_id=course.id).all()
    if existing:
        print(f"\n🗑️ Deleting {len(existing)} existing assignments...")
        for a in existing:
            db.session.delete(a)
        db.session.commit()
        print("✅ Existing assignments deleted!")
    
    # Create 5 new assignments
    print("\n📝 Creating new assignments...")
    
    assignments_data = [
        ("Python Assignment 1: Basics", "Basic Python programming concepts - Variables, Data Types, Loops", 7),
        ("Python Assignment 2: Functions", "Functions, Parameters, Return values in Python", 14),
        ("Python Assignment 3: OOP", "Object Oriented Programming - Classes, Objects, Inheritance", 21),
        ("Python Assignment 4: File Handling", "File I/O operations in Python", 28),
        ("Python Assignment 5: Modules", "Python Modules and Packages", 35)
    ]
    
    created = 0
    for title, desc, days in assignments_data:
        assignment = Assignment(
            course_id=course.id,
            trainer_id=trainer.id,
            title=title,
            description=desc,
            instructions="Submit your work as a Python file before the deadline.",
            total_marks=100,
            passing_marks=40,
            deadline=datetime.now() + timedelta(days=days),
            status='active'
        )
        db.session.add(assignment)
        print(f"  ✅ Created: {title}")
        created += 1
    
    db.session.commit()
    print(f"\n✅ Created {created} new Python assignments!")