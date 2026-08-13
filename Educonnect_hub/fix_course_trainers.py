# fix_course_trainers.py
from app import app, db, Course, User, Batch

with app.app_context():
    print("\n🚀 FIXING COURSE-TRAINER MAPPING")
    print("="*60)
    
    # Trainer to Batch mapping
    trainer_batch_map = {
        'Madhumitha': 'Batch A - Morning',
        'Divyashri': 'Batch B - Afternoon',
        'Arunkumar': 'Batch C - Afternoon',
        'Abirami': 'Batch D - Evening',
        'Thirunila': 'Batch E - Evening',
        'Meera': 'Batch F - Night'
    }
    
    # Get all trainers
    trainers = User.query.filter_by(role='trainer').all()
    trainer_dict = {t.name: t for t in trainers}
    
    # Get all batches
    batches = Batch.query.all()
    
    print("\n📝 Updating courses with correct trainers...")
    updated = 0
    
    for batch in batches:
        # Find which trainer this batch belongs to
        trainer_name = None
        for t_name, b_name in trainer_batch_map.items():
            if b_name == batch.batch_name:
                trainer_name = t_name
                break
        
        if trainer_name:
            trainer = trainer_dict.get(trainer_name)
            if trainer:
                # Find course for this batch
                course = Course.query.get(batch.course_id)
                if course:
                    # Update course trainer
                    if course.trainer_id != trainer.id:
                        course.trainer_id = trainer.id
                        db.session.add(course)
                        updated += 1
                        print(f"  ✅ {course.title} -> {trainer_name}")
                else:
                    print(f"  ❌ No course found for batch: {batch.batch_name}")
            else:
                print(f"  ❌ Trainer not found: {trainer_name}")
        else:
            print(f"  ⚠️ No mapping for: {batch.batch_name}")
    
    db.session.commit()
    print(f"\n✅ Updated {updated} courses with correct trainers!")