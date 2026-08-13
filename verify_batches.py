# verify_batches.py
from app import app, db, User, Batch, Enrollment

with app.app_context():
    print("\n📊 FINAL VERIFICATION")
    print("="*60)
    
    # Show all batches with student counts
    batches = Batch.query.order_by(Batch.id).all()
    print("\n📚 All Batches:")
    print("-"*60)
    for batch in batches:
        enrollments = Enrollment.query.filter_by(batch_id=batch.id).all()
        students = [User.query.get(e.student_id) for e in enrollments if User.query.get(e.student_id)]
        print(f"\n{batch.batch_name}")
        print(f"  Total Students: {len(students)}/30")
        for student in students:
            print(f"    👤 {student.name} - {student.email}")
    
    # Show trainer wise
    print("\n" + "="*60)
    print("👨‍🏫 TRAINER WISE STUDENTS")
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
    total = 0
    
    for trainer in trainers:
        batch_name = trainer_batch_map.get(trainer.name)
        if batch_name:
            batch = Batch.query.filter_by(batch_name=batch_name).first()
            if batch:
                enrollments = Enrollment.query.filter_by(batch_id=batch.id).all()
                students = [User.query.get(e.student_id) for e in enrollments if User.query.get(e.student_id)]
                print(f"\n👨‍🏫 {trainer.name}")
                print(f"  📚 {batch.batch_name}")
                for student in students:
                    print(f"    👤 {student.name} - {student.email}")
                print(f"  📊 Total: {len(students)} students")
                total += len(students)
            else:
                print(f"\n👨‍🏫 {trainer.name}")
                print("  ❌ No batch found")
    
    print("\n" + "="*60)
    print(f"📊 Total Students Enrolled: {total}")
    print("="*60)