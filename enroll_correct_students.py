from app import app, db, User, Course, Enrollment, Batch
from datetime import datetime, timedelta

def enroll_correct_students():
    with app.app_context():
        print("="*60)
        print("📝 ENROLLING STUDENTS AS PER YOUR LIST")
        print("="*60)

        # ============================================
        # STUDENT ENROLLMENT MAPPING
        # ============================================
        enrollment_map = {
            'madhu@trainer.com': {
                'course': 'Python Programming',
                'students': [
                    'nithya@gmail.com',
                    'jaya@gmail.com',
                    'keerthi@gmail.com',
                    'vaishnavi@gmail.com'
                ]
            },
            'divya@trainer.com': {
                'course': 'React JS - Complete Guide',
                'students': [
                    'sanjay@gmail.com',
                    'praveen@gmail.com',
                    'mahalakshmi@gmail.com',
                    'vicky@gmail.com'
                ]
            },
            'arun@trainer.com': {
                'course': 'Node.js Backend Development',
                'students': [
                    'jenifer@gmail.com',
                    'swetha@gmail.com',
                    'vaisak@gmail.com',
                    'nishanth@gmail.com'
                ]
            },
            'abi@trainer.com': {
                'course': 'Java Programming',
                'students': [
                    'deepakshri@gmail.com',
                    'varshini@gmail.com',
                    'dharun@gmail.com',
                    'dharshini@gmail.com'
                ]
            },
            'nila@trainer.com': {
                'course': 'Machine Learning Basics',
                'students': [
                    'kalai@gmail.com',
                    'revathi@gmail.com',
                    'ganesh@gmail.com',
                    'surya@gmail.com'
                ]
            },
            'meera@trainer.com': {
                'course': 'JavaScript Fundamentals',
                'students': [
                    'pavithra@gmail.com',
                    'asina@gmail.com',
                    'mydhili@gmail.com',
                    'narmatha@gmail.com'
                ]
            }
        }

        # ============================================
        # DELETE ALL EXISTING ENROLLMENTS
        # ============================================
        print("\n🗑️ Deleting all existing enrollments...")
        count = Enrollment.query.count()
        Enrollment.query.delete()
        db.session.commit()
        print(f"✅ Deleted {count} enrollments")

        # Reset batch counts
        batches = Batch.query.all()
        for b in batches:
            b.current_students = 0
        db.session.commit()
        print(f"✅ Reset {len(batches)} batch student counts")

        # ============================================
        # ENROLL STUDENTS
        # ============================================
        total_enrolled = 0

        for trainer_email, data in enrollment_map.items():
            trainer = User.query.filter_by(email=trainer_email).first()
            if not trainer:
                print(f"❌ Trainer not found: {trainer_email}")
                continue

            course = Course.query.filter_by(title=data['course']).first()
            if not course:
                print(f"❌ Course not found: {data['course']}")
                continue

            # Get or create batch for this course
            batch = Batch.query.filter_by(course_id=course.id).first()
            if not batch:
                batch = Batch(
                    course_id=course.id,
                    batch_name=f"{trainer.name}'s Batch",
                    start_date=datetime.now() + timedelta(days=1),
                    end_date=datetime.now() + timedelta(days=30),
                    schedule_time="Mon/Wed/Fri 10:00 AM",
                    max_students=30,
                    status="upcoming"
                )
                db.session.add(batch)
                db.session.commit()
                print(f"✅ Created batch for: {course.title}")

            print(f"\n📚 {trainer.name} → {course.title}")

            for student_email in data['students']:
                student = User.query.filter_by(email=student_email).first()
                if not student:
                    print(f"  ❌ Student not found: {student_email}")
                    continue

                # Check if already enrolled
                existing = Enrollment.query.filter_by(
                    student_id=student.id,
                    course_id=course.id
                ).first()

                if existing:
                    print(f"  ⏭️ {student.name} already enrolled")
                    continue

                enrollment = Enrollment(
                    student_id=student.id,
                    course_id=course.id,
                    batch_id=batch.id,
                    payment_status='completed',
                    status='active'
                )
                db.session.add(enrollment)
                total_enrolled += 1
                print(f"  ✅ {student.name} → {course.title}")

        db.session.commit()

        # ============================================
        # SUMMARY
        # ============================================
        print("\n" + "="*60)
        print(f"✅ {total_enrolled} students enrolled successfully!")
        print("="*60)

        print("\n📊 ENROLLMENT SUMMARY:")
        for trainer_email, data in enrollment_map.items():
            trainer = User.query.filter_by(email=trainer_email).first()
            if trainer:
                course = Course.query.filter_by(title=data['course']).first()
                if course:
                    count = Enrollment.query.filter_by(course_id=course.id).count()
                    print(f"  {trainer.name} → {data['course']}: {count} students")

        print("\n" + "="*60)
        print("✅ Now students can see their course assignments!")
        print("📌 Restart: python app.py")
        print("="*60)

if __name__ == '__main__':
    enroll_correct_students()