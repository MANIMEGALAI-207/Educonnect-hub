# enroll_correct.py
from app import app, db, User, Course, Enrollment, Batch

with app.app_context():
    print("\n🚀 ENROLLING CORRECT STUDENTS (4 PER TRAINER)")
    print("="*60)
    
    # Student to Course mapping (4 per trainer)
    student_course_map = {
        # Madhumitha's students -> Python
        'Nithya': 'Python',
        'Jayalakshmi': 'Python',
        'Keerthi': 'Python',
        'Vaishnavi': 'Python',
        
        # Divyashri's students -> React JS
        'Sanjay': 'React JS - Complete Guide',
        'Praveen': 'React JS - Complete Guide',
        'Mahalakshmi': 'React JS - Complete Guide',
        'Vicky': 'React JS - Complete Guide',
        
        # Arunkumar's students -> Node.js
        'Jenifer': 'Node.js Backend Development',
        'Swetha': 'Node.js Backend Development',
        'Vaisak': 'Node.js Backend Development',
        'Nishanth': 'Node.js Backend Development',
        
        # Abirami's students -> Java
        'Deepakshri': 'Java',
        'Varshini': 'Java',
        'Dharun': 'Java',
        'Dharshini': 'Java',
        
        # Thirunila's students -> Machine Learning
        'Kalai': 'Machine Learning',
        'Revathi': 'Machine Learning',
        'Ganesh': 'Machine Learning',
        'Surya': 'Machine Learning',
        
        # Meera's students -> JavaScript
        'Pavithra': 'JavaScript Fundamentals',
        'Asina': 'JavaScript Fundamentals',
        'Mydhili': 'JavaScript Fundamentals',
        'Narmatha': 'JavaScript Fundamentals'
    }
    
    enrolled = 0
    for student_name, course_title in student_course_map.items():
        # Find student
        student = User.query.filter_by(name=student_name, role='student').first()
        if not student:
            print(f"  ❌ Student not found: {student_name}")
            continue
        
        # Find course
        course = Course.query.filter_by(title=course_title).first()
        if not course:
            print(f"  ❌ Course not found: {course_title}")
            continue
        
        # Find batch for this course
        batch = Batch.query.filter_by(course_id=course.id).first()
        if not batch:
            print(f"  ❌ No batch for: {course_title}")
            continue
        
        # Enroll
        enrollment = Enrollment(
            student_id=student.id,
            course_id=course.id,
            batch_id=batch.id,
            payment_status='completed',
            status='active'
        )
        db.session.add(enrollment)
        print(f"  ✅ {student_name} -> {course_title}")
        enrolled += 1
    
    db.session.commit()
    print(f"\n✅ Total students enrolled: {enrolled}")