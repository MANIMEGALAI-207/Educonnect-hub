# auto_submit_all_quizzes.py
from app import app, db, User, Quiz, QuizAttempt, QuizQuestion
from datetime import datetime, timedelta
import random

with app.app_context():
    print("\n🚀 AUTO-SUBMIT QUIZZES FOR ALL STUDENTS")
    print("="*60)
    
    # Get all students
    students = User.query.filter_by(role='student').all()
    
    if not students:
        print("❌ No students found!")
        exit()
    
    total_attempts = 0
    
    for student in students:
        print(f"\n👤 {student.name}")
        
        # Get all quizzes for this student's enrolled courses
        from app import Enrollment
        enrollments = Enrollment.query.filter_by(student_id=student.id).all()
        
        for enrollment in enrollments:
            course = enrollment.course
            quizzes = Quiz.query.filter_by(course_id=course.id).all()
            
            if not quizzes:
                print(f"  📚 {course.title}: No quizzes")
                continue
            
            print(f"  📚 {course.title}: {len(quizzes)} quizzes")
            
            for quiz in quizzes:
                # Check if already attempted
                existing = QuizAttempt.query.filter_by(
                    quiz_id=quiz.id,
                    student_id=student.id
                ).first()
                
                if existing:
                    print(f"    ℹ️ Already attempted: {quiz.title}")
                    continue
                
                # Get all questions for this quiz
                questions = QuizQuestion.query.filter_by(quiz_id=quiz.id).all()
                
                if not questions:
                    print(f"    ⚠️ No questions found for: {quiz.title}")
                    continue
                
                # Randomly answer questions (some wrong)
                correct_count = 0
                total_questions = len(questions)
                
                for question in questions:
                    # 70% chance correct, 30% chance wrong
                    if random.random() < 0.7:
                        # Correct answer
                        correct_count += 1
                    # If wrong, just skip (answer not recorded)
                
                # Calculate score
                score = round((correct_count / total_questions) * 100, 2) if total_questions > 0 else 0
                
                # Create attempt
                attempt = QuizAttempt(
                    quiz_id=quiz.id,
                    student_id=student.id,
                    score=score,
                    total_questions=total_questions,
                    correct_answers=correct_count,
                    attempted_at=datetime.now() - timedelta(minutes=random.randint(5, 15))
                )
                db.session.add(attempt)
                total_attempts += 1
                
                print(f"    ✅ {quiz.title}: {correct_count}/{total_questions} correct ({score}%)")
    
    db.session.commit()
    print("\n" + "="*60)
    print(f"✅ Total quiz attempts: {total_attempts}")