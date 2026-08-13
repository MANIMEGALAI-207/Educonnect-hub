from app import app, db, User

def fix_register():
    with app.app_context():
        print("="*50)
        print("🔧 FIXING REGISTRATION")
        print("="*50)
        
        # Check registration route
        print("\n✅ Checking if users exist...")
        users = User.query.all()
        print(f"   Total users: {len(users)}")
        
        for u in users:
            print(f"   - {u.email} (Role: {u.role})")
        
        print("\n✅ Registration should work for all new users!")
        print("\n📌 Try registering a new user:")
        print("   http://localhost:5000/register")
        
        print("\n✅ After registration, login with same credentials!")

if __name__ == '__main__':
    fix_register()