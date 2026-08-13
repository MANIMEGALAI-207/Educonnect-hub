# add_back_buttons_fixed.py
import os
import re

print("\n🚀 ADDING BACK BUTTONS TO ALL TEMPLATES")
print("="*40)

# Templates to add back buttons
templates = {
    'trainer': {
        'dashboard.html': 'index',
        'assignments.html': 'trainer_dashboard',
        'materials.html': 'trainer_dashboard',
        'quizzes.html': 'trainer_dashboard',
        'students.html': 'trainer_dashboard',
        'marks.html': 'trainer_dashboard',
        'assignment_create.html': 'trainer_assignments',
        'assignment_edit.html': 'trainer_assignments',
        'quiz_create.html': 'trainer_quizzes',
        'quiz_edit.html': 'trainer_quizzes',
        'create_course.html': 'trainer_dashboard'
    },
    'student': {
        'dashboard.html': 'index',
        'courses.html': 'student_dashboard',
        'schedule.html': 'student_dashboard',
        'notes.html': 'student_dashboard',
        'assignments.html': 'student_dashboard',
        'quizzes.html': 'student_dashboard',
        'marks.html': 'student_dashboard',
        'certificates.html': 'student_dashboard',
        'course_detail_view.html': 'student_courses',
        'quiz_attend.html': 'student_quizzes',
        'profile.html': 'student_dashboard'
    },
    'admin': {
        'dashboard.html': 'index',
        'users.html': 'admin_dashboard',
        'courses.html': 'admin_dashboard',
        'batches.html': 'admin_dashboard',
        'edit_user.html': 'admin_users',
        'edit_course.html': 'admin_courses',
        'edit_batch.html': 'admin_batches'
    }
}

for folder, files in templates.items():
    for file, back_url in files.items():
        path = f'templates/{folder}/{file}'
        if os.path.exists(path):
            try:
                # ✅ Read with UTF-8 encoding
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check if back button already exists
                if 'Back' in content and 'btn-secondary' in content:
                    print(f"  ℹ️ Already has back button: {path}")
                    continue
                
                # Add back button after {% block content %}
                back_button = f'''
<div class="mb-3">
    <a href="{{{{ url_for('{back_url}') }}}}" class="btn btn-secondary">
        <i class="fas fa-arrow-left"></i> Back
    </a>
</div>
'''
                content = content.replace('{% block content %}', '{% block content %}\n' + back_button)
                
                # ✅ Write with UTF-8 encoding
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"  ✅ Added back button: {path}")
                
            except Exception as e:
                print(f"  ❌ Error with {path}: {e}")

print("\n✅ All back buttons added successfully!")