from app import app, db, LiveSession, Course, Batch, User

with app.app_context():
    # Get trainer
    trainer = User.query.filter_by(email='madhu@trainer.com').first()
    
    if trainer:
        print(f"Trainer: {trainer.name}")
        
        # Get courses
        courses = Course.query.filter_by(trainer_id=trainer.id).all()
        print(f"Courses: {len(courses)}")
        
        # Get sessions
        live_count = 0
        for course in courses:
            for batch in course.batches:
                for session in batch.sessions:
                    print(f"  Session: {session.topic} - Status: {session.status}")
                    if session.status == 'live':
                        live_count += 1
        
        print(f"Live Count: {live_count}")
    else:
        print("Trainer not found!")
exit()