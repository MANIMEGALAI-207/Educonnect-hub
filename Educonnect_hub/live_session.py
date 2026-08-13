from app import app, db, LiveSession, Batch, Course

with app.app_context():
    # Check all live sessions
    sessions = LiveSession.query.all()
    print("\n📊 All Live Sessions:")
    for s in sessions:
        batch = Batch.query.get(s.batch_id)
        course = Course.query.get(batch.course_id) if batch else None
        print(f"  {s.topic} - {course.title if course else 'Unknown'} - {s.status}")
exit()