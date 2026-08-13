import os

# This script creates the missing template files

profile_html = '''{% extends "base.html" %}
{% block title %}My Profile{% endblock %}
{% block extra_css %}
<style>
    .profile-avatar {
        width: 150px;
        height: 150px;
        border-radius: 50%;
        object-fit: cover;
        border: 3px solid #007bff;
        padding: 5px;
    }
    .profile-card {
        border-radius: 15px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        overflow: hidden;
    }
    .profile-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
    }
</style>
{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-md-8">
        <div class="card profile-card">
            <div class="profile-header">
                <div class="d-flex align-items-center">
                    <div class="me-3">
                        <i class="fas fa-user-circle fa-5x"></i>
                    </div>
                    <div>
                        <h2 class="mb-0">{{ current_user.name }}</h2>
                        <p class="mb-0">
                            <i class="fas fa-envelope"></i> {{ current_user.email }}
                            <br>
                            <i class="fas fa-user-tag"></i> Role: 
                            <span class="badge bg-{% if current_user.is_admin() %}danger{% elif current_user.is_trainer() %}info{% else %}success{% endif %}">
                                {{ current_user.role|title }}
                            </span>
                        </p>
                    </div>
                </div>
            </div>
            <div class="card-body">
                <h5><i class="fas fa-edit"></i> Edit Profile</h5>
                <hr>
                <form method="POST" action="{{ url_for('update_profile') }}">
                    <div class="mb-3">
                        <label for="name" class="form-label">Full Name</label>
                        <input type="text" class="form-control" id="name" name="name" value="{{ current_user.name }}" required>
                    </div>
                    <div class="mb-3">
                        <label for="email" class="form-label">Email Address</label>
                        <input type="email" class="form-control" id="email" name="email" value="{{ current_user.email }}" required>
                        <small class="text-muted">Changing email will update your login credentials.</small>
                    </div>
                    <button type="submit" class="btn btn-primary"><i class="fas fa-save"></i> Update Profile</button>
                </form>
                <hr>
                <h5><i class="fas fa-key"></i> Security</h5>
                <a href="{{ url_for('change_password') }}" class="btn btn-warning"><i class="fas fa-lock"></i> Change Password</a>
            </div>
        </div>
    </div>
</div>
{% endblock %}'''

change_password_html = '''{% extends "base.html" %}
{% block title %}Change Password{% endblock %}
{% block content %}
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card shadow">
            <div class="card-header bg-warning text-dark">
                <h4><i class="fas fa-key"></i> Change Password</h4>
            </div>
            <div class="card-body">
                <form method="POST" action="{{ url_for('change_password') }}">
                    <div class="mb-3">
                        <label for="old_password" class="form-label">Current Password</label>
                        <input type="password" class="form-control" id="old_password" name="old_password" required>
                    </div>
                    <div class="mb-3">
                        <label for="new_password" class="form-label">New Password</label>
                        <input type="password" class="form-control" id="new_password" name="new_password" required>
                        <small class="text-muted">Password must be at least 6 characters.</small>
                    </div>
                    <div class="mb-3">
                        <label for="confirm_password" class="form-label">Confirm New Password</label>
                        <input type="password" class="form-control" id="confirm_password" name="confirm_password" required>
                    </div>
                    <button type="submit" class="btn btn-primary"><i class="fas fa-check"></i> Change Password</button>
                    <a href="{{ url_for('profile') }}" class="btn btn-secondary"><i class="fas fa-arrow-left"></i> Back to Profile</a>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}'''

# Create files
with open('templates/profile.html', 'w', encoding='utf-8') as f:
    f.write(profile_html)
print('✅ Created: templates/profile.html')

with open('templates/change_password.html', 'w', encoding='utf-8') as f:
    f.write(change_password_html)
print('✅ Created: templates/change_password.html')

print('\n🎉 Profile pages created!')
print('📌 Now restart your app: python app.py')