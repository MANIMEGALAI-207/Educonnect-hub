from app import app, db, LiveSession, Batch, Course, User

with app.app_context():
    # Get all live sessions
    live_sessions = LiveSession.query.filter_by(status='live').all()
    print("="*50)
    print("LIVE SESSIONS:")
    print("="*50)
    
    for session in live_sessions:
        batch = Batch.query.get(session.batch_id)
        course = Course.query.get(batch.course_id)
        trainer = User.query.get(course.trainer_id)
        print(f"Session: {session.topic}")
        print(f"  Batch: {batch.batch_name}")
        print(f"  Course: {course.title}")
        print(f"  Trainer: {trainer.name} ({trainer.email})")
        print("-"*30)
exit()