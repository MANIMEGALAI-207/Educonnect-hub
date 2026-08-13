from app import app, db
from datetime import datetime, timedelta

with app.app_context():
    # Create all tables
    print("📊 Creating database tables...")
    db.create_all()
    print("✅ Tables created successfully!")

    # Create Admin if not exists
    from app import User
    admin = User.query.filter_by(email='admin@educonnect.com').first()
    if not admin:
        admin = User(
            name='System Admin',
            email='admin@educonnect.com',
            role='admin',
            is_approved=True,
            is_active=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print('✅ Admin created')

    print('\n🎉 Setup complete!')
    print('📋 Admin Login: admin@educonnect.com / admin123')
    print('\n✅ Now run: python setup_courses.py')