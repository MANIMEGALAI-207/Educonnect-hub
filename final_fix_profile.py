import os

profile_html = '''{% extends "base.html" %}
{% block title %}My Profile{% endblock %}
{% block content %}
<div class="container mt-4">
    <div class="row">
        <div class="col-md-8 mx-auto">
            <div class="card shadow">
                <div class="card-header bg-primary text-white">
                    <h4><i class="fas fa-user-circle"></i> My Profile</h4>
                </div>
                <div class="card-body">
                    <div class="text-center mb-4">
                        <i class="fas fa-user-circle fa-5x text-primary"></i>
                        <h3 class="mt-2">{{ current_user.name }}</h3>
                        <p class="text-muted">{{ current_user.email }}</p>
                        <span class="badge bg-{% if current_user.is_admin() %}danger{% elif current_user.is_trainer() %}info{% else %}success{% endif %}">
                            {{ current_user.role|title }}
                        </span>
                    </div>
                    <hr>
                    <h5><i class="fas fa-edit"></i> Edit Profile</h5>
                    <form method="POST" action="{{ url_for('update_profile') }}">
                        <div class="mb-3">
                            <label class="form-label">Full Name</label>
                            <input type="text" class="form-control" name="name" value="{{ current_user.name }}" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Email Address</label>
                            <input type="email" class="form-control" value="{{ current_user.email }}" disabled>
                            <small class="text-muted">Email cannot be changed</small>
                        </div>
                        <button type="submit" class="btn btn-primary"><i class="fas fa-save"></i> Update Profile</button>
                    </form>
                    <hr>
                    <h5><i class="fas fa-key"></i> Security</h5>
                    <a href="{{ url_for('change_password') }}" class="btn btn-warning"><i class="fas fa-lock"></i> Change Password</a>
                    <hr>
                    <h5><i class="fas fa-info-circle"></i> Account Info</h5>
                    <div class="row">
                        <div class="col-md-6">
                            <p><strong>User ID:</strong> {{ current_user.id }}</p>
                            <p><strong>Role:</strong> {{ current_user.role|title }}</p>
                        </div>
                        <div class="col-md-6">
                            <p><strong>Status:</strong> <span class="badge bg-{% if current_user.is_active %}success{% else %}danger{% endif %}">{% if current_user.is_active %}Active{% else %}Inactive{% endif %}</span></p>
                            <p><strong>Joined:</strong> {{ current_user.created_at.strftime('%B %d, %Y') }}</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}'''

change_html = '''{% extends "base.html" %}
{% block title %}Change Password{% endblock %}
{% block content %}
<div class="container mt-4">
    <div class="row">
        <div class="col-md-6 mx-auto">
            <div class="card shadow">
                <div class="card-header bg-warning text-dark">
                    <h4><i class="fas fa-key"></i> Change Password</h4>
                </div>
                <div class="card-body">
                    <form method="POST" action="{{ url_for('change_password') }}">
                        <div class="mb-3">
                            <label class="form-label">Current Password</label>
                            <input type="password" class="form-control" name="old_password" required>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">New Password</label>
                            <input type="password" class="form-control" name="new_password" required>
                            <small class="text-muted">Password must be at least 6 characters.</small>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Confirm Password</label>
                            <input type="password" class="form-control" name="confirm_password" required>
                        </div>
                        <button type="submit" class="btn btn-primary"><i class="fas fa-check"></i> Change Password</button>
                        <a href="{{ url_for('profile') }}" class="btn btn-secondary"><i class="fas fa-arrow-left"></i> Back</a>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}'''

os.makedirs('templates', exist_ok=True)

with open('templates/profile.html', 'w', encoding='utf-8') as f:
    f.write(profile_html)
print('✅ Created: templates/profile.html')

with open('templates/change_password.html', 'w', encoding='utf-8') as f:
    f.write(change_html)
print('✅ Created: templates/change_password.html')

print('\n🎉 Profile templates created!')
print('📌 Restart: python app.py')