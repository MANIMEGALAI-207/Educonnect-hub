# fix_enrollments_final.py
from app import app, db, User, Course, Batch, Enrollment

with app.app_context():
    print("\n🚀 FIXING ENROLLMENTS")
    print("="*60)
    
    # Clear all enrollments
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
    
    # Student to Batch mapping (4 students per batch)
    student_batch_map = {
        # Batch A - Madhumitha (4 students)
        'Nithya': 'Batch A - Morning',
        'Jayalakshmi': 'Batch A - Morning',
        'Keerthi': 'Batch A - Morning',
        'Vaishnavi': 'Batch A - Morning',
        
        # Batch B - Divyashri (4 students)
        'Sanjay': 'Batch B - Afternoon',
        'Praveen': 'Batch B - Afternoon',
        'Mahalakshmi': 'Batch B - Afternoon',
        'Vicky': 'Batch B - Afternoon',
        
        # Batch C - Arunkumar (4 students)
        'Jenifer': 'Batch C - Afternoon',
        'Swetha': 'Batch C - Afternoon',
        'Vaisak': 'Batch C - Afternoon',
        'Nishanth': 'Batch C - Afternoon',
        
        # Batch D - Abirami (4 students)
        'Deepakshri': 'Batch D - Evening',
        'Varshini': 'Batch D - Evening',
        'Dharun': 'Batch D - Evening',
        'Dharshini': 'Batch D - Evening',
        
        # Batch E - Thirunila (4 students)
        'Kalai': 'Batch E - Evening',
        'Revathi': 'Batch E - Evening',
        'Ganesh': 'Batch E - Evening',
        'Surya': 'Batch E - Evening',
        
        # Batch F - Meera (4 students)
        'Pavithra': 'Batch F - Night',
        'Asina': 'Batch F - Night',
        'Mydhili': 'Batch F - Night',
        'Narmatha': 'Batch F - Night'
    }
    
    print("\n📝 Enrolling students to correct batches...")
    enrolled = 0
    
    for student_name, batch_name in student_batch_map.items():
        # Find student
        student = User.query.filter_by(name=student_name, role='student').first()
        if not student:
            print(f"  ❌ Student not found: {student_name}")
            continue
        
        # Find batch
        batch = Batch.query.filter_by(batch_name=batch_name).first()
        if not batch:
            print(f"  ❌ Batch not found: {batch_name}")
            continue
        
        # Create enrollment
        enrollment = Enrollment(
            student_id=student.id,
            course_id=batch.course_id,
            batch_id=batch.id,
            payment_status='completed',
            status='active'
        )
        db.session.add(enrollment)
        
        # Update batch count
        batch.current_students = (batch.current_students or 0) + 1
        
        print(f"  ✅ {student_name} -> {batch_name}")
        enrolled += 1
    
    db.session.commit()
    
    print("\n" + "="*60)
    print(f"✅ Total students enrolled: {enrolled}")
    print("="*60)