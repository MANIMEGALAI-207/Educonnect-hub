# verify.py
from app import app, db, User, Batch, Enrollment

with app.app_context():
    print("\n📊 FINAL VERIFICATION")
    print("="*60)
    
    # Show all batches
    batches = Batch.query.all()
    print("\n📚 All Batches:")
    for batch in batches:
        enrollments = Enrollment.query.filter_by(batch_id=batch.id).all()
        print(f"  {batch.batch_name} - {len(enrollments)} students")
    
    # Show trainer wise students
    print("\n👨‍🏫 Trainer Wise Students:")
    print("-"*40)
    
    trainers = User.query.filter_by(role='trainer').all()
    total = 0
    
    for trainer in trainers:
        print(f"\n{trainer.name}:")
        
        # Find which batch this trainer teaches
        # Based on trainer name, assign to correct batch
        batch_mapping = {
            'Madhumitha': 'Batch A - Morning',
            'Divyashri': 'Batch B - Afternoon',
            'Arunkumar': 'Batch C - Afternoon',
            'Abirami': 'Batch D - Evening',
            'Thirunila': 'Batch E - Evening',
            'Meera': 'Batch F - Night'
        }
        
        batch_name = batch_mapping.get(trainer.name)
        if batch_name:
            batch = Batch.query.filter_by(batch_name=batch_name).first()
            if batch:
                enrollments = Enrollment.query.filter_by(batch_id=batch.id).all()
                for enrollment in enrollments:
                    student = User.query.get(enrollment.student_id)
                    if student:
                        print(f"  👤 {student.name} - {student.email}")
                        total += 1
                print(f"  📊 Total: {len(enrollments)} students")
            else:
                print("  ❌ No batch found")
        else:
            print("  ❌ No batch mapping")
    
    print("\n" + "="*60)
    print(f"📊 Total Students: {total}")
    print("="*60)