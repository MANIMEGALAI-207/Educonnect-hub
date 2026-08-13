# create_ml_course.py
from app import app, db, Course, User

with app.app_context():
    print("\n🚀 CREATING MACHINE LEARNING COURSE")
    print("="*60)
    
    # Find trainer for Machine Learning (Thirunila)
    trainer = User.query.filter_by(name='Thirunila', role='trainer').first()
    if not trainer:
        print("❌ Trainer 'Thirunila' not found!")
        trainers = User.query.filter_by(role='trainer').all()
        print("\nAvailable trainers:")
        for t in trainers:
            print(f"  {t.name}")
        exit()
    
    print(f"✅ Found trainer: {trainer.name} (ID: {trainer.id})")
    
    # Check if ML course already exists
    existing = Course.query.filter_by(title='Machine Learning').first()
    if existing:
        print(f"ℹ️ Machine Learning course already exists! (ID: {existing.id})")
        exit()
    
    # Create ML course
    course = Course(
        title='Machine Learning',
        description='Complete Machine Learning Course',
        price=25000,
        category='Data Science',
        trainer_id=trainer.id,
        is_published=True
    )
    db.session.add(course)
    db.session.commit()
    
    print(f"\n✅ Machine Learning course created successfully!")
    print(f"  ID: {course.id}")
    print(f"  Title: {course.title}")
    print(f"  Trainer: {trainer.name}")