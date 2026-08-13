# fix_comm_trainer.py
from app import app, db, User, Course, Assignment, Quiz

with app.app_context():
    print("\n🚀 FIXING COMMUNICATION SKILLS TRAINER")
    print("="*50)
    
    # Find Arunkumar
    arun = User.query.filter_by(name='Arunkumar', role='trainer').first()
    if not arun:
        print("❌ Arunkumar not found!")
        # List all trainers
        trainers = User.query.filter_by(role='trainer').all()
        print("\nAvailable trainers:")
        for t in trainers:
            print(f"  - {t.name} (ID: {t.id})")
        exit()
    
    print(f"👨‍🏫 Trainer: {arun.name} (ID: {arun.id})")
    
    # Find Communication Skills course
    comm_course = Course.query.filter_by(title='Communication skills').first()
    if not comm_course:
        print("❌ Communication Skills course not found!")
        exit()
    
    print(f"\n📚 Course: {comm_course.title} (ID: {comm_course.id})")
    print(f"  Current Trainer ID: {comm_course.trainer_id}")
    
    # Update course
    comm_course.trainer_id = arun.id
    db.session.add(comm_course)
    print(f"✅ Course trainer updated to: {arun.name}")
    
    # Update assignments
    assignments = Assignment.query.filter_by(course_id=comm_course.id).all()
    for a in assignments:
        a.trainer_id = arun.id
        db.session.add(a)
    print(f"✅ Updated {len(assignments)} assignments")
    
    # Update quizzes
    quizzes = Quiz.query.filter_by(course_id=comm_course.id).all()
    for q in quizzes:
        q.trainer_id = arun.id
        db.session.add(q)
    print(f"✅ Updated {len(quizzes)} quizzes")
    
    db.session.commit()
    
    print("\n" + "="*50)
    print("✅ ALL FIXED!")
    print("="*50)
    
    # Final verification
    print("\n📊 FINAL VERIFICATION")
    print("-" * 30)
    courses = Course.query.filter_by(trainer_id=arun.id).all()
    for c in courses:
        print(f"\n📚 {c.title}")
        assignments = Assignment.query.filter_by(course_id=c.id).all()
        print(f"  Assignments: {len(assignments)}")
        quizzes = Quiz.query.filter_by(course_id=c.id).all()
        print(f"  Quizzes: {len(quizzes)}")