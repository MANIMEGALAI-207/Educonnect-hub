# check.py
from app import app, db, User, Batch, Enrollment

with app.app_context():
    print("\n📊 MY DATA STATUS")
    print("="*50)
    
    # Check all trainers
    trainers = User.query.filter_by(role='trainer').all()
    print(f"\nTrainers: {len(trainers)}")
    for t in trainers:
        print(f"  👨‍🏫 {t.name} ({t.email})")
    
    # Check all students
    students = User.query.filter_by(role='student').all()
    print(f"\nStudents: {len(students)}")
    for s in students:
        print(f"  👤 {s.name} ({s.email})")
    
    # Check all batches
    batches = Batch.query.all()
    print(f"\nBatches: {len(batches)}")
    for b in batches:
        trainer = User.query.get(b.trainer_id)
        trainer_name = trainer.name if trainer else "No Trainer"
        print(f"  📚 {b.name} - Trainer: {trainer_name}")
    
    # Check enrollments
    enrollments = Enrollment.query.all()
    print(f"\nEnrollments: {len(enrollments)}")