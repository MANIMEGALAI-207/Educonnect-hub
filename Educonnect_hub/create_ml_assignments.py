# create_ml_assignments.py
from app import app, db, Assignment, Course, User
from datetime import datetime, timedelta

with app.app_context():
    print("\n🚀 CREATING MACHINE LEARNING ASSIGNMENTS")
    print("="*60)
    
    # Find ML course
    course = Course.query.filter_by(title='Machine Learning').first()
    if not course:
        print("❌ Machine Learning course not found!")
        exit()
    
    print(f"✅ Found course: {course.title} (ID: {course.id})")
    
    # Find trainer (Thirunila)
    trainer = User.query.filter_by(name='Thirunila', role='trainer').first()
    if not trainer:
        print("❌ Trainer Thirunila not found!")
        exit()
    
    # Check existing assignments
    existing = Assignment.query.filter_by(course_id=course.id).count()
    if existing > 0:
        print(f"ℹ️ {existing} assignments already exist for Machine Learning")
    
    # Create assignments
    assignments_data = [
        ("ML Assignment 1: Introduction", "Introduction to Machine Learning", 7),
        ("ML Assignment 2: Regression", "Linear and Logistic Regression", 14),
        ("ML Assignment 3: Classification", "Classification Algorithms", 21),
        ("ML Assignment 4: Clustering", "Clustering Algorithms", 28),
        ("ML Assignment 5: Neural Networks", "Neural Networks Basics", 35)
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
    print(f"\n✅ Created {created} new Machine Learning assignments!")