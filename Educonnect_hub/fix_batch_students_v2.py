from app import app, db, User, Batch, Enrollment

def fix_batch_students():
    with app.app_context():
        print("="*60)
        print("📚 FIXING BATCH STUDENTS (Using Batch Names)")
        print("="*60)
        
        # 1. Delete all existing enrollments
        print("\n🗑️ Deleting old enrollments...")
        Enrollment.query.delete()
        db.session.commit()
        print("✅ All enrollments deleted!")
        
        # 2. Define batches by name
        batch_students = {
            'Batch A - Morning': ['Nithya', 'Jayalakshmi', 'Keerthi', 'Vaishnavi'],
            'Batch B - Afternoon': ['Sanjay', 'Praveen', 'Mahalakshmi', 'Vicky'],
            'Batch C - Afternoon': ['Jenifer', 'Swetha', 'Vaisak', 'Nishanth'],
            'Batch D - Evening': ['Deepakshri', 'Varshini', 'Dharun', 'Dharshini'],
            'Batch E - Evening': ['Kalai', 'Revathi', 'Ganesh', 'Surya'],
            'Batch F - Night': ['Pavithra', 'Asina', 'Mydhili', 'Narmatha']
        }
        
        # 3. Enroll students
        print("\n📝 Enrolling students...")
        enrolled_count = 0
        
        for batch_name, student_names in batch_students.items():
            # Find batch by name
            batch = Batch.query.filter_by(batch_name=batch_name).first()
            if not batch:
                print(f"❌ Batch not found: {batch_name}")
                continue
            
            print(f"\n📚 Batch: {batch.batch_name} (ID: {batch.id})")
            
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
        
        # 4. Update batch counts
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