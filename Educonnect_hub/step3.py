from app import app, db, Course, Assignment, Quiz, QuizQuestion, User
from datetime import datetime, timedelta

with app.app_context():
    # Find Communication Skills course
    comm_course = Course.query.filter_by(title='Communication skills').first()
    if not comm_course:
        print("❌ Course not found!")
        exit()
    
    print(f"📚 Course: {comm_course.title}")
    
    # Find Arunkumar
    arun = User.query.filter_by(name='Arunkumar', role='trainer').first()
    if not arun:
        print("❌ Arunkumar not found!")
        exit()
    
    print(f"👨‍🏫 Trainer: {arun.name}")
    
    # Check existing assignments
    existing_assignments = Assignment.query.filter_by(course_id=comm_course.id).all()
    existing_titles = [a.title for a in existing_assignments]
    print(f"\n📝 Existing Assignments: {len(existing_assignments)}")
    for a in existing_assignments:
        print(f"  - {a.title}")
    
    # Define required assignments
    required_assignments = [
        "Assignment 1: Communication Basics",
        "Assignment 2: Verbal Communication",
        "Assignment 3: Non-Verbal Communication",
        "Assignment 4: Written Communication",
        "Assignment 5: Presentation Skills"
    ]
    
    # Create only missing assignments
    created_count = 0
    for title in required_assignments:
        if title not in existing_titles:
            assignment = Assignment(
                course_id=comm_course.id,
                trainer_id=arun.id,
                title=title,
                description=f"Complete the {title} assignment",
                total_marks=100,
                passing_marks=40,
                deadline=datetime.now() + timedelta(days=7 * (required_assignments.index(title) + 1)),
                status='active'
            )
            db.session.add(assignment)
            print(f"  ✅ Created: {title}")
            created_count += 1
        else:
            print(f"  ℹ️ Already exists: {title}")
    
    db.session.commit()
    
    # Check existing quizzes
    existing_quizzes = Quiz.query.filter_by(course_id=comm_course.id).all()
    print(f"\n📝 Existing Quizzes: {len(existing_quizzes)}")
    
    # Create quiz only if not exists
    if not existing_quizzes:
        quiz = Quiz(
            course_id=comm_course.id,
            trainer_id=arun.id,
            title="Communication Skills Quiz",
            description="Test your communication skills knowledge",
            total_marks=100,
            duration_minutes=15
        )
        db.session.add(quiz)
        db.session.commit()
        print(f"  ✅ Created: {quiz.title}")
        
        # Add questions
        questions = [
            ("What is the most important skill in communication?", "Listening", "Speaking", "Writing", "Reading", "A"),
            ("Which of these is a verbal communication skill?", "Body language", "Eye contact", "Speaking clearly", "Gestures", "C"),
            ("What is non-verbal communication?", "Written words", "Body language and gestures", "Email communication", "Phone calls", "B"),
            ("Which is an example of written communication?", "Phone call", "Presentation", "Email", "Meeting", "C"),
            ("What is active listening?", "Hearing words", "Understanding and responding", "Ignoring speaker", "Looking away", "B")
        ]
        
        for q_text, opt_a, opt_b, opt_c, opt_d, answer in questions:
            q = QuizQuestion(
                quiz_id=quiz.id,
                question=q_text,
                option_a=opt_a,
                option_b=opt_b,
                option_c=opt_c,
                option_d=opt_d,
                correct_answer=answer,
                marks=20
            )
            db.session.add(q)
        
        db.session.commit()
        print(f"  ✅ Added {len(questions)} questions to quiz")
    else:
        print(f"  ℹ️ Quiz already exists: {existing_quizzes[0].title}")
    
    print(f"\n✅ Total created: {created_count} new assignments")
    print("✅ No existing data was deleted!")
exit()