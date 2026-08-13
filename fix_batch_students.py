from app import app, db, User, Course, Batch, Enrollment

def fix_batch_students():
    with app.app_context():
        print("="*60)
        print("📚 FIXING BATCH STUDENTS")
        print("="*60)
        
        # 1. Delete all existing enrollments
        print("\n🗑️ Deleting old enrollments...")
        Enrollment.query.delete()
        db.session.commit()
        print("✅ All enrollments deleted!")
        
        # 2. Get all batches
        batches = Batch.query.all()
        print(f"\n📅 Found {len(batches)} batches")
        
        # 3. Student lists for each batch
        batch_students = {
            1: ['Nithya', 'Jayalakshmi', 'Keerthi', 'Vaishnavi'],      # Python
            2: ['Sanjay', 'Praveen', 'Mahalakshmi', 'Vicky'],          # React JS
            3: ['Jenifer', 'Swetha', 'Vaisak', 'Nishanth'],          # Node.js
            4: ['Deepakshri', 'Varshini', 'Dharun', 'Dharshini'],        # Java
            5: ['Kalai', 'Revathi', 'Ganesh', 'Surya'],               # Machine Learning
            6: ['Pavithra', 'Asina', 'Mydhili', 'Narmatha']         # JavaScript
        }
        
        # 4. Enroll students
        print("\n📝 Enrolling students...")
        enrolled_count = 0
        
        for batch_id, student_names in batch_students.items():
            batch = Batch.query.get(batch_id)
            if not batch:
                print(f"❌ Batch {batch_id} not found!")
                continue
            
            for student_name in student_names:
                student = User.query.filter_by(name=student_name, role='student').first()
                if not student:
                    print(f"  ❌ {student_name} not found")
                    continue
                
                enrollment = Enrollment(
                    student_id=student.id,
                    course_id=batch.course_id,
                    batch_id=batch.id,
                    payment_status='completed',
                    status='active'
                )
                db.session.add(enrollment)
                enrolled_count += 1
                print(f"  ✅ {student.name} → {batch.batch_name}")
        
        db.session.commit()
        
        # 5. Update batch counts
        print("\n📊 Updating batch counts...")
        for batch in Batch.query.all():
            count = Enrollment.query.filter_by(batch_id=batch.id).count()
            batch.current_students = count
            db.session.commit()
            print(f"  {batch.batch_name}: {count} students")
        
        print("\n" + "="*60)
        print(f"🎉 {enrolled_count} students enrolled successfully!")
        print("="*60)
        print("\n📌 Now refresh the Batches page!")
        print("="*60)

if __name__ == '__main__':
    fix_batch_students()