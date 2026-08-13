# check_ml_course.py
from app import app, db, Course

with app.app_context():
    print("\n📚 CHECKING MACHINE LEARNING COURSE")
    print("="*60)
    
    ml_course = Course.query.filter_by(title='Machine Learning').first()
    if ml_course:
        print(f"✅ Machine Learning course found!")
        print(f"  ID: {ml_course.id}")
        print(f"  Title: {ml_course.title}")
        print(f"  Trainer ID: {ml_course.trainer_id}")
    else:
        print("❌ Machine Learning course not found!")