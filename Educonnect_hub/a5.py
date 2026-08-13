from app import app, db, User, Course, Batch, Enrollment, Attendance
from datetime import datetime, timedelta
import random

with app.app_context():
    print("\n🚀 CREATING ATTENDANCE RECORDS")
    print("="*60)
    
    # Get all courses
    courses = Course.query.all()
    
    # Status options
    statuses = ['present', 'present', 'present', 'present', 'absent', 'late']
    
    total_records = 0
    
    for course in courses:
        print(f"\n📚 Course: {course.title}")
        
        # Get batch for this course
        batch = Batch.query.filter_by(course_id=course.id).first()
        if not batch:
            print(f"  ❌ No batch found for {course.title}")
            continue
        
        # Get students enrolled in this course
        enrollments = Enrollment.query.filter_by(course_id=course.id).all()
        
        if not enrollments:
            print(f"  ❌ No students enrolled")
            continue
        
        print(f"  👤 Students: {len(enrollments)}")
        
        # Generate dates for last 2-3 months (60-90 days)
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=random.randint(60, 90))
        
        # Generate attendance for each student
        for enrollment in enrollments:
            student = enrollment.student
            if not student:
                continue
            
            # Generate random attendance records
            # 70-80% present, 10-15% absent, 5-10% late
            current_date = start_date
            
            # Skip weekends (Saturday, Sunday)
            weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
            
            records_count = 0
            while current_date <= end_date:
                # Skip weekends
                if current_date.weekday() < 5:  # Monday=0, Sunday=6
                    # Random status (70% present, 15% absent, 15% late)
                    rand = random.random()
                    if rand < 0.70:
                        status = 'present'
                    elif rand < 0.85:
                        status = 'absent'
                    else:
                        status = 'late'
                    
                    # Check if attendance already exists
                    existing = Attendance.query.filter_by(
                        student_id=student.id,
                        batch_id=batch.id,
                        date=current_date
                    ).first()
                    
                    if not existing:
                        attendance = Attendance(
                            student_id=student.id,
                            batch_id=batch.id,
                            date=current_date,
                            status=status,
                            marked_by=1  # Admin or trainer ID
                        )
                        db.session.add(attendance)
                        records_count += 1
                        total_records += 1
                
                current_date += timedelta(days=1)
            
            print(f"    👤 {student.name}: {records_count} records")
    
    db.session.commit()
    print("\n" + "="*60)
    print(f"✅ Total attendance records created: {total_records}")
    print("="*60)