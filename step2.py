from app import app, db, Course, User, Assignment, Quiz

with app.app_context():
    # Find Communication Skills course
    comm_course = Course.query.filter_by(title='Communication skills').first()
    if not comm_course:
        print("❌ Communication Skills course not found!")
        exit()
    
    print(f"📚 Course: {comm_course.title} (ID: {comm_course.id})")
    
    # Find Arunkumar
    arun = User.query.filter_by(name='Arunkumar', role='trainer').first()
    if not arun:
        print("❌ Arunkumar not found!")
        exit()
    
    print(f"👨‍🏫 Trainer: {arun.name} (ID: {arun.id})")
    
    # Check current trainer
    current_trainer = User.query.get(comm_course.trainer_id)
    print(f"📌 Current Trainer: {current_trainer.name if current_trainer else 'None'}")
    
    # Update trainer to Arunkumar (if not already)
    if comm_course.trainer_id != arun.id:
        comm_course.trainer_id = arun.id
        db.session.add(comm_course)
        db.session.commit()
        print(f"✅ Trainer updated to: {arun.name}")
    else:
        print(f"ℹ️ Trainer already: {arun.name}")
    
    # Check existing assignments
    assignments = Assignment.query.filter_by(course_id=comm_course.id).all()
    print(f"\n📝 Existing Assignments: {len(assignments)}")
    for a in assignments:
        print(f"  - {a.title}")
    
    # Check existing quizzes
    quizzes = Quiz.query.filter_by(course_id=comm_course.id).all()
    print(f"📝 Existing Quizzes: {len(quizzes)}")
    for q in quizzes:
        print(f"  - {q.title}")
    
    print("\n✅ No deletions done! Everything is safe.")
exit()