from app import app, db, Course, User

with app.app_context():
    # Check Communication Skills course
    comm_course = Course.query.filter_by(title='Communication skills').first()
    if comm_course:
        print(f"\n📚 Communication Skills Course:")
        print(f"  ID: {comm_course.id}")
        print(f"  Trainer ID: {comm_course.trainer_id}")
        trainer = User.query.get(comm_course.trainer_id)
        print(f"  Current Trainer: {trainer.name if trainer else 'None'}")
    else:
        print("❌ Course not found!")
        
    # Check Arunkumar
    arun = User.query.filter_by(name='Arunkumar', role='trainer').first()
    if arun:
        print(f"\n👨‍🏫 Arunkumar: ID {arun.id}")
        
        # Check Arunkumar's courses
        from app import Course
        courses = Course.query.filter_by(trainer_id=arun.id).all()
        print(f"  Courses taught by Arunkumar:")
        for c in courses:
            print(f"    - {c.title} (ID: {c.id})")
exit()