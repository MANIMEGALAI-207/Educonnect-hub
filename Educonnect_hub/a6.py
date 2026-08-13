from app import app, db, User, Course, Attendance

with app.app_context():
    print("\n📊 ATTENDANCE SUMMARY")
    print("="*60)
    
    # Get all students
    students = User.query.filter_by(role='student').all()
    
    for student in students:
        print(f"\n👤 {student.name}")
        
        # Get attendance for this student
        records = Attendance.query.filter_by(student_id=student.id).all()
        
        if records:
            total = len(records)
            present = len([r for r in records if r.status == 'present'])
            absent = len([r for r in records if r.status == 'absent'])
            late = len([r for r in records if r.status == 'late'])
            
            percentage = round((present / total) * 100, 2) if total > 0 else 0
            
            print(f"  📊 Total: {total}")
            print(f"  ✅ Present: {present} ({percentage}%)")
            print(f"  ❌ Absent: {absent}")
            print(f"  ⏳ Late: {late}")
        else:
            print("  ❌ No attendance records")
exit()