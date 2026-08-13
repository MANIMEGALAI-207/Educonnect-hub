# fix_final.py
from app import app, db, User, Batch, Enrollment
from datetime import datetime

with app.app_context():
    print("\n🚀 FIXING BATCHES AND STUDENTS")
    print("="*60)
    
    # Step 1: Delete last 3 batches (Madhumitha's, Abirami's, Thirunila's)
    print("\n🗑️ Deleting unwanted batches...")
    unwanted_batches = [
        "Madhumitha's Batch",
        "Abirami's Batch", 
        "Thirunila's Batch"
    ]
    
    for batch_name in unwanted_batches:
        batch = Batch.query.filter_by(batch_name=batch_name).first()
        if batch:
            # Delete enrollments first
            Enrollment.query.filter_by(batch_id=batch.id).delete()
            db.session.delete(batch)
            print(f"  ✅ Deleted: {batch_name}")
        else:
            print(f"  ℹ️ Not found: {batch_name}")
    
    db.session.commit()
    
    # Step 2: Assign students to correct batches (Batch A to F)
    print("\n📝 Assigning students to correct batches...")
    
    # Student to batch mapping (based on trainer)
    student_batch_map = {
        # Madhumitha's students -> Batch A
        'Nithya': 'Batch A - Morning',
        'Jayalakshmi': 'Batch A - Morning',
        'Keerthi': 'Batch A - Morning',
        'Vaishnavi': 'Batch A - Morning',
        # Divyashri's students -> Batch B
        'Sanjay': 'Batch B - Afternoon',
        'Praveen': 'Batch B - Afternoon',
        'Mahalakshmi': 'Batch B - Afternoon',
        'Vicky': 'Batch B - Afternoon',
        # Arunkumar's students -> Batch C
        'Jenifer': 'Batch C - Afternoon',
        'Swetha': 'Batch C - Afternoon',
        'Vaisak': 'Batch C - Afternoon',
        'Nishanth': 'Batch C - Afternoon',
        # Abirami's students -> Batch D
        'Deepakshri': 'Batch D - Evening',
        'Varshini': 'Batch D - Evening',
        'Dharun': 'Batch D - Evening',
        'Dharshini': 'Batch D - Evening',
        # Thirunila's students -> Batch E
        'Kalai': 'Batch E - Evening',
        'Revathi': 'Batch E - Evening',
        'Ganesh': 'Batch E - Evening',
        'Surya': 'Batch E - Evening',
        # Meera's students -> Batch F
        'Pavithra': 'Batch F - Night',
        'Asina': 'Batch F - Night',
        'Mydhili': 'Batch F - Night',
        'Narmatha': 'Batch F - Night'
    }
    
    # First, clear all existing enrollments
    print("\n🗑️ Clearing all existing enrollments...")
    Enrollment.query.delete()
    db.session.commit()
    print("  ✅ All enrollments cleared")
    
    # Enroll students to correct batches
    print("\n📝 Enrolling students to correct batches...")
    enrolled = 0
    for student_name, batch_name in student_batch_map.items():
        student = User.query.filter_by(name=student_name, role='student').first()
        if not student:
            print(f"  ❌ Student not found: {student_name}")
            continue
        
        batch = Batch.query.filter_by(batch_name=batch_name).first()
        if not batch:
            print(f"  ❌ Batch not found: {batch_name}")
            continue
        
        # Enroll
        enrollment = Enrollment(
            student_id=student.id,
            course_id=1,
            batch_id=batch.id,
            payment_status='completed',
            status='active'
        )
        db.session.add(enrollment)
        
        # Update batch student count
        batch.current_students = (batch.current_students or 0) + 1
        
        print(f"  ✅ {student_name} -> {batch_name}")
        enrolled += 1
    
    db.session.commit()
    
    print("\n" + "="*60)
    print(f"✅ Total students enrolled: {enrolled}")
    print("="*60)