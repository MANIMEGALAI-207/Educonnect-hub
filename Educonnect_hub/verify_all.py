# verify_all.py
from app import app, db, User, Course, Enrollment, Batch

with app.app_context():
    print("\n📊 FINAL VERIFICATION")
    print("="*60)
    
    # Check all batches with student counts
    batches = Batch.query.order_by(Batch.id).all()
    print("\n📚 Batches with student counts:")
    for batch in batches:
        course = Course.query.get(batch.course_id)
        course_name = course.title if course else "No Course"
        enrollments = Enrollment.query.filter_by(batch_id=batch.id).count()
        print(f"  {batch.batch_name} | {course_name} | {enrollments} students")
    
    # Check trainer wise
    print("\n👨‍🏫 Trainer wise students:")
    trainer_course_map = {
        'Madhumitha': 'Python',
        'Divyashri': 'React JS - Complete Guide',
        'Arunkumar': 'Node.js Backend Development',
        'Abirami': 'Java',
        'Thirunila': 'Machine Learning',
        'Meera': 'JavaScript Fundamentals'
    }
    
    trainers = User.query.filter_by(role='trainer').all()
    for trainer in trainers:
        course_title = trainer_course_map.get(trainer.name)
        if course_title:
            course = Course.query.filter_by(title=course_title).first()
            if course:
                students = []
                enrollments = Enrollment.query.filter_by(course_id=course.id).all()
                for e in enrollments:
                    student = User.query.get(e.student_id)
                    if student:
                        students.append(student)
                print(f"\n  👨‍🏫 {trainer.name}")
                print(f"    📚 {course_title}")
                for student in students:
                    print(f"      👤 {student.name}")
                print(f"    📊 Total: {len(students)} students")