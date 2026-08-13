# check_quiz_results.py
from app import app, db, User, Quiz, QuizAttempt

with app.app_context():
    print("\n📊 QUIZ RESULTS")
    print("="*60)
    
    students = User.query.filter_by(role='student').all()
    
    for student in students:
        print(f"\n👤 {student.name}")
        
        attempts = QuizAttempt.query.filter_by(student_id=student.id).all()
        
        if not attempts:
            print("  ❌ No quiz attempts")
            continue
        
        for attempt in attempts:
            quiz = Quiz.query.get(attempt.quiz_id)
            if quiz:
                print(f"  📝 {quiz.title}: {attempt.correct_answers}/{attempt.total_questions} correct")
                print(f"     Score: {attempt.score}%")
                print(f"     Time: {attempt.attempted_at.strftime('%Y-%m-%d %H:%M')}")