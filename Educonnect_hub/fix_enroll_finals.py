# fix_enrollments_final.py
from app import app, db, User, Batch, Enrollment
from datetime import datetime

with app.app_context():
    print("\n🚀 FINAL FIX - STUDENT ENROLLMENTS")
    print("="*60)
    
    # Get all trainers
    trainers = User.query.filter_by(role='trainer').all()
    trainer_dict = {t.name.lower(): t for t in trainers}
    
    # Student-Trainer mapping
    student_trainer_map = {
        # Madhumitha's students
        'nithya': 'madhumitha',
        'jayalakshmi': 'madhumitha',
        'keerthi': 'madhumitha',
        'vaishnavi': 'madhumitha',
        # Divyashri's students
        'sanjay': 'divyashri',
        'praveen': 'divyashri',
        'mahalakshmi': 'divyashri',
        'vicky': 'divyashri',
        # Arunkumar's students
        'jenifer': 'arunkumar',
        'swetha': 'arunkumar',
        'vaishak': 'arunkumar',
        'nishanth': 'arunkumar',
        # Abirami's students
        'deepakshri': 'abirami',
        'varshini': 'abirami',
        'dharm': 'abirami',
        'dharshini': 'abirami',
        # Thirunila's students
        'kalai': 'thirunila',
        'revathi': 'thirunila',
        'ganesh': 'thirunila',
        'surya': 'thirunila',
        # Meera's students
        'pavithra': 'meera',
        'asina': 'meera',
        'mydhili': 'meera',
        'narmatha': 'meera'
    }
    
    # Create batches for each trainer
    print("\n📚 Creating batches...")
    for trainer_name, trainer in trainer_dict.items():
        batch_name = f"{trainer_name.title()}'s Batch"
        batch = Batch.query.filter_by(batch_name=batch_name).first()
        
        if not batch:
            batch = Batch(
                batch_name=batch_name,
                course_id=1,
                start_date=datetime.now(),
                end_date=datetime.now(),
                schedule_time="Mon/Wed/Fri 10:00 AM",
                max_students=30,
                current_students=0,
                status='ongoing'
            )
            db.session.add(batch)
            print(f"  ✅ Created: {batch_name}")
        else:
            print(f"  ℹ️ Exists: {batch_name}")
    
    db.session.commit()
    
    # Enroll students
    print("\n📝 Enrolling students...")
    enrolled = 0
    for student_name, trainer_name in student_trainer_map.items():
        student = User.query.filter(db.func.lower(User.name) == student_name.lower()).first()
        if not student:
            print(f"  ❌ Student not found: {student_name}")
            continue
        
        trainer = trainer_dict.get(trainer_name.lower())
        if not trainer:
            print(f"  ❌ Trainer not found: {trainer_name}")
            continue
        
        batch_name = f"{trainer_name.title()}'s Batch"
        batch = Batch.query.filter_by(batch_name=batch_name).first()
        
        if not batch:
            print(f"  ❌ Batch not found: {trainer_name}")
            continue
        
        existing = Enrollment.query.filter_by(
            student_id=student.id,
            batch_id=batch.id
        ).first()
        
        if existing:
            print(f"  ℹ️ {student_name} already enrolled")
        else:
            enrollment = Enrollment(
                student_id=student.id,
                batch_id=batch.id,
                status='active'
            )
            db.session.add(enrollment)
            print(f"  ✅ {student_name} -> {trainer_name}")
            enrolled += 1
    
    db.session.commit()
    
    print("\n" + "="*60)
    print(f"✅ Total enrolled: {enrolled}")
    print("="*60)
    
    # Show summary
    print("\n📊 SUMMARY")
    print("-"*40)
    for trainer_name, trainer in trainer_dict.items():
        batch_name = f"{trainer_name.title()}'s Batch"
        batch = Batch.query.filter_by(batch_name=batch_name).first()
        if batch:
            count = Enrollment.query.filter_by(batch_id=batch.id).count()
            print(f"  {trainer_name.title()}: {count} students")
        else:
            print(f"  {trainer_name.title()}: No batch")