# update_batch_counts.py
from app import app, db, Batch, Enrollment

with app.app_context():
    print("\n🚀 UPDATING BATCH STUDENT COUNTS")
    print("="*60)
    
    # Get all batches
    batches = Batch.query.all()
    
    for batch in batches:
        # Count actual enrollments
        actual_count = Enrollment.query.filter_by(batch_id=batch.id).count()
        
        # Update batch count
        batch.current_students = actual_count
        db.session.add(batch)
        
        print(f"  {batch.batch_name}: {actual_count} students")
    
    db.session.commit()
    print("\n✅ All batch counts updated!")