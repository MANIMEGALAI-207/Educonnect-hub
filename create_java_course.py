# create_java_course.py
from app import app, db, Course, User

with app.app_context():
    print("\n🚀 CREATING JAVA COURSE")
    print("="*60)
    
    # Find trainer for Java (Abirami)
    trainer = User.query.filter_by(name='Abirami', role='trainer').first()
    if not trainer:
        print("❌ Trainer 'Abirami' not found!")
        # Check if trainer exists
        trainers = User.query.filter_by(role='trainer').all()
        print("\nAvailable trainers:")
        for t in trainers:
            print(f"  {t.name}")
        exit()
    
    # Check if Java course already exists
    existing = Course.query.filter_by(title='Java').first()
    if existing:
        print(f"ℹ️ Java course already exists! (ID: {existing.id})")
        exit()
    
    # Create Java course
    course = Course(
        title='Java',
        description='Complete Java Programming Course',
        price=499,
        category='Programming',
        trainer_id=trainer.id,
        is_published=True
    )
    db.session.add(course)
    db.session.commit()
    
    print(f"✅ Java course created successfully!")
    print(f"  ID: {course.id}")
    print(f"  Title: {course.title}")
    print(f"  Trainer: {trainer.name}")