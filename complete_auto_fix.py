# complete_auto_fix.py
from app import app, db, User, Course, Assignment, AssignmentSubmission, Enrollment
from datetime import datetime, timedelta
import os
import random

def run_all():
    with app.app_context():
        print("\n" + "="*60)
        print("🚀 COMPLETE AUTO FIX - ALL IN ONE")
        print("="*60)
        
        # Create folder
        folder = 'static/uploads/submissions'
        os.makedirs(folder, exist_ok=True)
        
        # Course data
        course_data = {
            'Python': {
                'files': [
                    ('python_basics.txt', 'print("Hello Python!")\nname = "Student"\nprint(f"Welcome {name}")'),
                    ('python_functions.txt', 'def add(a,b): return a+b\nprint(add(5,3))'),
                    ('python_oop.txt', 'class Student:\n  def __init__(self,name): self.name=name\ns=Student("John")'),
                    ('python_file.txt', 'with open("file.txt","w") as f: f.write("Hello")'),
                    ('python_modules.txt', 'import math\nprint(math.pi)')
                ],
                'students': ['Nithya', 'Jayalakshmi', 'Keerthi', 'Vaishnavi']
            },
            'React JS - Complete Guide': {
                'files': [
                    ('react_basics.txt', 'function App(){return <h1>React</h1>}'),
                    ('react_components.txt', 'class Comp extends React.Component{render(){return <div>Hi</div>}}'),
                    ('react_state.txt', 'const [count,setCount]=useState(0)')
                ],
                'students': ['Sanjay', 'Praveen', 'Mahalakshmi', 'Vicky']
            },
            'Node.js Backend Development': {
                'files': [
                    ('node_basics.txt', 'const http=require("http");\nhttp.createServer((req,res)=>res.end("Hello")).listen(3000)'),
                    ('node_express.txt', 'const express=require("express");\nconst app=express();\napp.get("/",(req,res)=>res.send("Hi"));\napp.listen(3000)'),
                    ('node_api.txt', 'app.get("/api",(req,res)=>res.json({msg:"Hello"}))')
                ],
                'students': ['Jenifer', 'Swetha', 'Vaisak', 'Nishanth']
            },
            'Java': {
                'files': [
                    ('java_basics.txt', 'public class Main{public static void main(String[] args){System.out.println("Java");}}'),
                    ('java_oop.txt', 'class Student{String name;Student(String n){name=n;}}'),
                    ('java_collections.txt', 'import java.util.*;\nList<String> list=new ArrayList<>();')
                ],
                'students': ['Deepakshri', 'Varshini', 'Dharun', 'Dharshini']
            },
            'Machine Learning': {
                'files': [
                    ('ml_intro.txt', '# ML Introduction\nprint("ML")'),
                    ('ml_regression.txt', 'from sklearn.linear_model import LinearRegression\nprint("Regression")'),
                    ('ml_classification.txt', 'from sklearn.ensemble import RandomForestClassifier\nprint("Classification")')
                ],
                'students': ['Kalai', 'Revathi', 'Ganesh', 'Surya']
            },
            'JavaScript Fundamentals': {
                'files': [
                    ('js_basics.txt', 'let name="Student";\nconsole.log(name)'),
                    ('js_functions.txt', 'const add=(a,b)=>a+b;\nconsole.log(add(5,3))'),
                    ('js_objects.txt', 'const obj={name:"John",age:20}')
                ],
                'students': ['Pavithra', 'Asina', 'Mydhili', 'Narmatha']
            }
        }
        
        total = 0
        
        for course_title, data in course_data.items():
            print(f"\n📚 {course_title}")
            course = Course.query.filter_by(title=course_title).first()
            if not course:
                print(f"  ❌ Course not found")
                continue
            
            assignments = Assignment.query.filter_by(course_id=course.id).all()
            if not assignments:
                print(f"  ❌ No assignments")
                continue
            
            # Create files
            for filename, content in data['files']:
                filepath = os.path.join(folder, filename)
                if not os.path.exists(filepath):
                    with open(filepath, 'w') as f:
                        f.write(content)
            
            # Submit for students
            for student_name in data['students']:
                student = User.query.filter_by(name=student_name, role='student').first()
                if not student:
                    continue
                
                for i, assignment in enumerate(assignments[:len(data['files'])]):
                    existing = AssignmentSubmission.query.filter_by(
                        assignment_id=assignment.id,
                        student_id=student.id
                    ).first()
                    
                    if not existing:
                        filename = data['files'][i % len(data['files'])][0]
                        submission = AssignmentSubmission(
                            assignment_id=assignment.id,
                            student_id=student.id,
                            file_url=f'/static/uploads/submissions/{filename}',
                            file_name=filename,
                            submitted_at=datetime.now() - timedelta(days=random.randint(1, 5)),
                            status='submitted'
                        )
                        db.session.add(submission)
                        total += 1
        
        db.session.commit()
        print(f"\n✅ Total submissions: {total}")
        
        # Grade submissions
        print("\n📝 Grading submissions...")
        submissions = AssignmentSubmission.query.filter_by(status='submitted').all()
        for sub in submissions:
            sub.marks_obtained = random.randint(65, 95)
            sub.status = 'graded'
            sub.feedback = f"Good work! You scored {sub.marks_obtained}%."
        db.session.commit()
        print(f"✅ Graded {len(submissions)} submissions")
        
        # Update progress
        print("\n📊 Updating progress...")
        students = User.query.filter_by(role='student').all()
        for student in students:
            for enrollment in Enrollment.query.filter_by(student_id=student.id).all():
                assignments = Assignment.query.filter_by(course_id=enrollment.course_id).all()
                if assignments:
                    completed = 0
                    for a in assignments:
                        sub = AssignmentSubmission.query.filter_by(
                            assignment_id=a.id,
                            student_id=student.id
                        ).first()
                        if sub and sub.status == 'graded':
                            completed += 1
                    enrollment.progress = round((completed / len(assignments)) * 100)
                else:
                    enrollment.progress = 0
        db.session.commit()
        print("✅ Progress updated!")
        
        print("\n" + "="*60)
        print("✅ ALL DONE! Restart your app now.")
        print("="*60)

if __name__ == '__main__':
    run_all()