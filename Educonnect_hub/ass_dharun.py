from app import app, db, Course, Assignment, Quiz, QuizQuestion, User
from datetime import datetime, timedelta

with app.app_context():
    # Find Communication Skills course
    course = Course.query.filter_by(title='Communication skills').first()
    if not course:
        print("❌ Course not found!")
        exit()
    
    print(f"📚 Course: {course.title}")
    
    # Find trainer (Meera)
    trainer = User.query.filter_by(name='Meera', role='trainer').first()
    if not trainer:
        trainer = User.query.filter_by(role='trainer').first()
        if not trainer:
            print("❌ No trainer found!")
            exit()
    
    print(f"👨‍🏫 Trainer: {trainer.name}")
    
    # Delete existing assignments
    Assignment.query.filter_by(course_id=course.id).delete()
    print("🗑️ Deleted existing assignments")
    
    # Delete existing quizzes
    Quiz.query.filter_by(course_id=course.id).delete()
    print("🗑️ Deleted existing quizzes")
    
    # Create 5 Assignments (100 marks each = 500)
    assignment_titles = [
        "Communication Basics",
        "Verbal Communication",
        "Non-Verbal Communication", 
        "Written Communication",
        "Presentation Skills"
    ]
    
    assignments = []
    for i, title in enumerate(assignment_titles):
        assignment = Assignment(
            course_id=course.id,
            trainer_id=trainer.id,
            title=f"Assignment {i+1}: {title}",
            description=f"Complete the {title} assignment",
            total_marks=100,
            passing_marks=40,
            deadline=datetime.now() + timedelta(days=7 * (i + 1)),
            status='active'
        )
        db.session.add(assignment)
        assignments.append(assignment)
        print(f"  ✅ Created: Assignment {i+1}: {title}")
    
    db.session.commit()
    
    # Create Quiz (100 marks)
    quiz = Quiz(
        course_id=course.id,
        trainer_id=trainer.id,
        title="Communication Skills Quiz",
        description="Test your communication skills knowledge",
        total_marks=100,
        duration_minutes=15
    )
    db.session.add(quiz)
    db.session.commit()
    print(f"  ✅ Created: {quiz.title}")
    
    # Add quiz questions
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
    
    print("\n✅ Total: 5 Assignments (500) + 1 Quiz (100) = 600 Marks")
exit()