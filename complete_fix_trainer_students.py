# complete_fix_trainer_students.py
from app import app, db, User, Batch, Enrollment, Course

with app.app_context():
    print("\n🚀 COMPLETE FIX - TRAINER STUDENTS")
    print("="*60)
    
    # Trainer to Batch mapping
    trainer_batch_map = {
        'Madhumitha': 'Batch A - Morning',
        'Divyashri': 'Batch B - Afternoon',
        'Arunkumar': 'Batch C - Afternoon',
        'Abirami': 'Batch D - Evening',
        'Thirunila': 'Batch E - Evening',
        'Meera': 'Batch F - Night'
    }
    
    # First, clear all existing enrollments
    print("\n🗑️ Clearing all enrollments...")
    Enrollment.query.delete()
    db.session.commit()
    print("  ✅ All enrollments cleared")
    
    # Reset batch counts
    print("\n🔄 Resetting batch counts...")
    batches = Batch.query.all()
    for batch in batches:
        batch.current_students = 0
        db.session.add(batch)
    db.session.commit()
    print("  ✅ Batch counts reset")
    
    # Student to Batch mapping
    student_batch_map = {
        'Nithya': 'Batch A - Morning', 'Jayalakshmi': 'Batch A - Morning',
        'Keerthi': 'Batch A - Morning', 'Vaishnavi': 'Batch A - Morning',
        'Sanjay': 'Batch B - Afternoon', 'Praveen': 'Batch B - Afternoon',
        'Mahalakshmi': 'Batch B - Afternoon', 'Vicky': 'Batch B - Afternoon',
        'Jenifer': 'Batch C - Afternoon', 'Swetha': 'Batch C - Afternoon',
        'Vaisak': 'Batch C - Afternoon', 'Nishanth': 'Batch C - Afternoon',
        'Deepakshri': 'Batch D - Evening', 'Varshini': 'Batch D - Evening',
        'Dharun': 'Batch D - Evening', 'Dharshini': 'Batch D - Evening',
        'Kalai': 'Batch E - Evening', 'Revathi': 'Batch E - Evening',
        'Ganesh': 'Batch E - Evening', 'Surya': 'Batch E - Evening',
        'Pavithra': 'Batch F - Night', 'Asina': 'Batch F - Night',
        'Mydhili': 'Batch F - Night', 'Narmatha': 'Batch F - Night'
    }
    
    # Enroll students to correct batches
    print("\n📝 Enrolling students to correct batches...")
    for student_name, batch_name in student_batch_map.items():
        student = User.query.filter_by(name=student_name, role='student').first()
        if not student:
            print(f"  ❌ Student not found: {student_name}")
            continue
        
        batch = Batch.query.filter_by(batch_name=batch_name).first()
        if not batch:
            print(f"  ❌ Batch not found: {batch_name}")
            continue
        
        enrollment = Enrollment(
            student_id=student.id,
            course_id=1,
            batch_id=batch.id,
            payment_status='completed',
            status='active'
        )
        db.session.add(enrollment)
        batch.current_students = (batch.current_students or 0) + 1
        print(f"  ✅ {student_name} -> {batch_name}")
    
    db.session.commit()
    
    # Verify
    print("\n" + "="*60)
    print("📊 VERIFICATION")
    print("="*60)
    
    for trainer_name, batch_name in trainer_batch_map.items():
        batch = Batch.query.filter_by(batch_name=batch_name).first()
        if batch:
            enrollments = Enrollment.query.filter_by(batch_id=batch.id).all()
            students = [User.query.get(e.student_id) for e in enrollments if User.query.get(e.student_id)]
            print(f"\n👨‍🏫 {trainer_name}: {len(students)} students")
            for student in students:
                print(f"    👤 {student.name}")
    
    print("\n" + "="*60)
    print("✅ FIX COMPLETED!")
    print("="*60)