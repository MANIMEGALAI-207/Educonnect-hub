from app import app, db, Course, Assignment, Quiz, User

with app.app_context():
    # Find Arunkumar
    arun = User.query.filter_by(name='Arunkumar', role='trainer').first()
    if not arun:
        print("❌ Arunkumar not found!")
        exit()
    
    print(f"👨‍🏫 Arunkumar (ID: {arun.id})")
    
    # Find Communication Skills course
    comm_course = Course.query.filter_by(title='Communication skills').first()
    if not comm_course:
        print("❌ Communication Skills course not found!")
        exit()
    
    print(f"\n📚 Course: {comm_course.title}")
    
    # Update course trainer
    if comm_course.trainer_id != arun.id:
        comm_course.trainer_id = arun.id
        db.session.add(comm_course)
        print(f"✅ Course trainer updated to: {arun.name}")
    else:
        print(f"ℹ️ Course trainer already: {arun.name}")
    
    # Update all assignments
    assignments = Assignment.query.filter_by(course_id=comm_course.id).all()
    updated = 0
    for a in assignments:
        if a.trainer_id != arun.id:
            a.trainer_id = arun.id
            db.session.add(a)
            updated += 1
    print(f"✅ Updated {updated} assignments")
    
    # Update all quizzes
    quizzes = Quiz.query.filter_by(course_id=comm_course.id).all()
    updated_q = 0
    for q in quizzes:
        if q.trainer_id != arun.id:
            q.trainer_id = arun.id
            db.session.add(q)
            updated_q += 1
    print(f"✅ Updated {updated_q} quizzes")
    
    db.session.commit()
    print("\n✅ All updated successfully!")
exit()