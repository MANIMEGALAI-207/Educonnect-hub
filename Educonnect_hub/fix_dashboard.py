from app import app, db, LiveSession, Course, Batch

with app.app_context():
    print("="*60)
    print("🔍 CHECKING DASHBOARD DATA")
    print("="*60)
    
    # Check all trainers
    from app import User
    trainers = User.query.filter_by(role='trainer', is_approved=True).all()
    
    for trainer in trainers:
        print(f"\n👤 Trainer: {trainer.name}")
        print(f"   Email: {trainer.email}")
        
        # Get courses
        courses = Course.query.filter_by(trainer_id=trainer.id).all()
        print(f"   Courses: {len(courses)}")
        
        # Get sessions
        all_sessions = []
        for course in courses:
            for batch in course.batches:
                for session in batch.sessions:
                    all_sessions.append(session)
        
        print(f"   Total Sessions: {len(all_sessions)}")
        live_count = sum(1 for s in all_sessions if s.status == 'live')
        print(f"   Live Sessions: {live_count}")
        
        if live_count > 0:
            print(f"   ✅ This trainer should see {live_count} live classes!")
        else:
            print(f"   ⚠️ No live sessions for this trainer")
    
    print("\n" + "="*60)
    print("✅ If you see live sessions, restart the app!")
    print("="*60)