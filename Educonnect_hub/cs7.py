from app import app, db, User, Course, Assignment, Quiz

with app.app_context():
    # Find Arunkumar
    arun = User.query.filter_by(name='Arunkumar', role='trainer').all()
    
    for trainer in arun:
        print(f"\n👨‍🏫 {trainer.name} (ID: {trainer.id})")
        print("-" * 40)
        
        # Get courses
        courses = Course.query.filter_by(trainer_id=trainer.id).all()
        print(f"📚 Courses: {len(courses)}")
        for c in courses:
            print(f"  - {c.title} (ID: {c.id})")
            
            # Get assignments
            assignments = Assignment.query.filter_by(course_id=c.id).all()
            print(f"    📝 Assignments: {len(assignments)}")
            for a in assignments:
                print(f"      - {a.title}")
            
            # Get quizzes
            quizzes = Quiz.query.filter_by(course_id=c.id).all()
            print(f"    📝 Quizzes: {len(quizzes)}")
            for q in quizzes:
                print(f"      - {q.title}")
exit()