# verify_correct.py
from app import app, db, User, Course, Enrollment

with app.app_context():
    print("\n📊 CORRECT DISTRIBUTION - 4 PER TRAINER")
    print("="*60)
    
    # Trainer to Course mapping
    trainer_course_map = {
        'Madhumitha': 'Python',
        'Divyashri': 'React JS - Complete Guide',
        'Arunkumar': 'Node.js Backend Development',
        'Abirami': 'Java',
        'Thirunila': 'Machine Learning',
        'Meera': 'JavaScript Fundamentals'
    }
    
    trainers = User.query.filter_by(role='trainer').all()
    total_students = 0
    
    for trainer in trainers:
        course_title = trainer_course_map.get(trainer.name)
        if course_title:
            course = Course.query.filter_by(title=course_title).first()
            if course:
                enrollments = Enrollment.query.filter_by(course_id=course.id).all()
                students = []
                for e in enrollments:
                    student = User.query.get(e.student_id)
                    if student:
                        students.append(student)
                
                print(f"\n👨‍🏫 {trainer.name}")
                print(f"  📚 {course_title}")
                if students:
                    for student in students:
                        print(f"    👤 {student.name}")
                else:
                    print("    ❌ No students")
                print(f"  📊 Total: {len(students)} students")
                total_students += len(students)
            else:
                print(f"\n👨‍🏫 {trainer.name}")
                print(f"  ❌ Course not found: {course_title}")
        else:
            print(f"\n👨‍🏫 {trainer.name}")
            print(f"  ❌ No course mapping")
    
    print("\n" + "="*60)
    print(f"📊 Total Students: {total_students}")
    print("="*60)