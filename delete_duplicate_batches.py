# delete_duplicate_batches.py
from app import app, db, Batch, Course, Enrollment

with app.app_context():
    print("\n🗑️ DELETING DUPLICATE BATCHES")
    print("="*60)
    
    # Find all batches
    batches = Batch.query.order_by(Batch.id).all()
    
    # Track batches to keep
    keep_batch_ids = []
    
    # Batch D - Keep only one (prefer with course)
    batch_d_list = [b for b in batches if b.batch_name == 'Batch D - Evening']
    if len(batch_d_list) > 1:
        # Keep the one with a course
        keep = None
        for b in batch_d_list:
            if b.course_id:
                course = Course.query.get(b.course_id)
                if course and course.title == 'Java':
                    keep = b
                    break
        if not keep:
            keep = batch_d_list[0]
        
        keep_batch_ids.append(keep.id)
        for b in batch_d_list:
            if b.id != keep.id:
                print(f"  🗑️ Deleting duplicate: {b.batch_name} (ID: {b.id})")
                # Delete enrollments first
                Enrollment.query.filter_by(batch_id=b.id).delete()
                db.session.delete(b)
    else:
        for b in batch_d_list:
            keep_batch_ids.append(b.id)
    
    # Batch E - Keep only one (prefer with course)
    batch_e_list = [b for b in batches if b.batch_name == 'Batch E - Evening']
    if len(batch_e_list) > 1:
        keep = None
        for b in batch_e_list:
            if b.course_id:
                course = Course.query.get(b.course_id)
                if course and course.title == 'Machine Learning':
                    keep = b
                    break
        if not keep:
            keep = batch_e_list[0]
        
        keep_batch_ids.append(keep.id)
        for b in batch_e_list:
            if b.id != keep.id:
                print(f"  🗑️ Deleting duplicate: {b.batch_name} (ID: {b.id})")
                Enrollment.query.filter_by(batch_id=b.id).delete()
                db.session.delete(b)
    else:
        for b in batch_e_list:
            keep_batch_ids.append(b.id)
    
    db.session.commit()
    print("\n✅ Duplicate batches deleted!")