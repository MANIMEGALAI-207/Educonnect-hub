from app import app, db, Batch, Enrollment, LiveSession

def reset_all():
    with app.app_context():
        print("="*60)
        print("🔄 RESETTING ALL BATCHES, SESSIONS & ENROLLMENTS")
        print("="*60)
        
        # 1. Delete all Live Sessions
        sessions = LiveSession.query.all()
        print(f"Deleting {len(sessions)} live sessions...")
        for s in sessions:
            db.session.delete(s)
        db.session.commit()
        
        # 2. Delete all Enrollments
        enrollments = Enrollment.query.all()
        print(f"Deleting {len(enrollments)} enrollments...")
        for e in enrollments:
            db.session.delete(e)
        db.session.commit()
        
        # 3. Delete all Batches
        batches = Batch.query.all()
        print(f"Deleting {len(batches)} batches...")
        for b in batches:
            db.session.delete(b)
        db.session.commit()
        
        print("\n" + "="*60)
        print("✅ ALL CLEARED!")
        print(f"   Batches: {Batch.query.count()}")
        print(f"   Enrollments: {Enrollment.query.count()}")
        print(f"   Live Sessions: {LiveSession.query.count()}")
        print("="*60)
        
        print("\n📌 Now you can create new batches!")
        print("📌 Login as Admin → Batches → Create New Batch")

if __name__ == '__main__':
    reset_all()