from app import app, db, Course, Assignment, Quiz, User

with app.app_context():
    # Find Communication Skills course
    comm_course = Course.query.filter_by(title='Communication skills').first()
    if not comm_course:
        print("❌ Communication Skills course not found!")
        exit()
    
    print(f"\n📚 Course: {comm_course.title}")
    print(f"  ID: {comm_course.id}")
    print(f"  Trainer ID: {comm_course.trainer_id}")
    
    trainer = User.query.get(comm_course.trainer_id)
    print(f"  Trainer: {trainer.name if trainer else 'None'}")
    
    # Check assignments
    assignments = Assignment.query.filter_by(course_id=comm_course.id).all()
    print(f"\n📝 Assignments: {len(assignments)}")
    for a in assignments:
        print(f"  - {a.title} (Trainer ID: {a.trainer_id})")
    
    # Check quizzes
    quizzes = Quiz.query.filter_by(course_id=comm_course.id).all()
    print(f"\n📝 Quizzes: {len(quizzes)}")
    for q in quizzes:
        print(f"  - {q.title} (Trainer ID: {q.trainer_id})")
exit()