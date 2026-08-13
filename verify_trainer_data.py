# verify_trainer_data.py
from app import app, db, User, Batch, Enrollment

with app.app_context():
    print("\n📊 VERIFYING TRAINER STUDENTS DATA")
    print("="*60)
    
    trainer_batch_map = {
        'Madhumitha': 'Batch A - Morning',
        'Divyashri': 'Batch B - Afternoon',
        'Arunkumar': 'Batch C - Afternoon',
        'Abirami': 'Batch D - Evening',
        'Thirunila': 'Batch E - Evening',
        'Meera': 'Batch F - Night'
    }
    
    trainers = User.query.filter_by(role='trainer').all()
    
    for trainer in trainers:
        batch_name = trainer_batch_map.get(trainer.name)
        print(f"\n👨‍🏫 {trainer.name}")
        
        if batch_name:
            batch = Batch.query.filter_by(batch_name=batch_name).first()
            if batch:
                enrollments = Enrollment.query.filter_by(batch_id=batch.id).all()
                print(f"  📚 {batch.batch_name}")
                for enrollment in enrollments:
                    student = User.query.get(enrollment.student_id)
                    if student:
                        print(f"    👤 {student.name} - {student.email}")
                print(f"  📊 Total: {len(enrollments)} students")
            else:
                print("  ❌ Batch not found")
        else:
            print("  ❌ No mapping")