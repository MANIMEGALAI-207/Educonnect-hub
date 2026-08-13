import os

html_content = '''{% extends "base.html" %}
{% block title %}Manage Courses{% endblock %}
{% block content %}

<h2><i class="fas fa-book"></i> Manage Courses</h2>
<hr>

<!-- Create Course Form -->
<div class="card mb-4">
    <div class="card-header bg-primary text-white">
        <i class="fas fa-plus-circle"></i> Create New Course
    </div>
    <div class="card-body">
        <form method="POST" action="{{ url_for('create_course') }}">
            <div class="row">
                <div class="col-md-4 mb-2">
                    <input type="text" class="form-control" name="title" placeholder="Course Title" required>
                </div>
                <div class="col-md-3 mb-2">
                    <input type="text" class="form-control" name="category" placeholder="Category">
                </div>
                <div class="col-md-2 mb-2">
                    <input type="number" step="0.01" class="form-control" name="price" placeholder="Price" value="0">
                </div>
                <div class="col-md-3 mb-2">
                    <select class="form-select" name="trainer_id" required>
                        <option value="">Select Trainer</option>
                        {% for trainer in trainers %}
                            <option value="{{ trainer.id }}">{{ trainer.name }}</option>
                        {% endfor %}
                    </select>
                </div>
            </div>
            <div class="row">
                <div class="col-md-9 mb-2">
                    <textarea class="form-control" name="description" placeholder="Course Description" rows="2"></textarea>
                </div>
                <div class="col-md-3 mb-2">
                    <button type="submit" class="btn btn-success w-100">
                        <i class="fas fa-plus"></i> Create Course
                    </button>
                </div>
            </div>
        </form>
    </div>
</div>

<!-- Course List -->
<div class="card">
    <div class="card-header bg-info text-white">
        <i class="fas fa-list"></i> All Courses ({{ courses|length }})
    </div>
    <div class="card-body">
        {% if courses %}
        <div class="table-responsive">
            <table class="table table-striped table-hover">
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Title</th>
                        <th>Trainer</th>
                        <th>Price</th>
                        <th>Category</th>
                        <th>Status</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {% for course in courses %}
                    <tr>
                        <td>{{ loop.index }}</td>
                        <td><strong>{{ course.title }}</strong></td>
                        <td>{{ course.trainer.name if course.trainer else 'Unassigned' }}</td>
                        <td>₹{{ course.price }}</td>
                        <td><span class="badge bg-secondary">{{ course.category or 'General' }}</span></td>
                        <td>
                            <span class="badge bg-{% if course.is_published %}success{% else %}warning{% endif %}" id="status-{{ course.id }}">
                                {% if course.is_published %}
                                    <i class="fas fa-check-circle"></i> Published
                                {% else %}
                                    <i class="fas fa-clock"></i> Draft
                                {% endif %}
                            </span>
                        </td>
                        <td>
                            <button class="btn btn-sm btn-{% if course.is_published %}warning{% else %}success{% endif %}" 
                                    onclick="togglePublish({{ course.id }})">
                                <i class="fas fa-{% if course.is_published %}eye-slash{% else %}eye{% endif %}"></i>
                                {% if course.is_published %}Unpublish{% else %}Publish{% endif %}
                            </button>
                            <button class="btn btn-sm btn-danger" onclick="deleteCourse({{ course.id }})">
                                <i class="fas fa-trash"></i>
                            </button>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        {% else %}
        <div class="alert alert-info text-center">
            <i class="fas fa-info-circle"></i> No courses created yet.
        </div>
        {% endif %}
    </div>
</div>

<script>
function togglePublish(courseId) {
    if (confirm('Are you sure you want to change the publication status?')) {
        fetch(`/admin/courses/${courseId}/publish`, { 
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                location.reload();
            } else {
                alert('Error: ' + data.message);
            }
        })
        .catch(error => {
            alert('Network error. Please try again.');
            console.error('Error:', error);
        });
    }
}

function deleteCourse(courseId) {
    if (confirm('Are you sure you want to delete this course?')) {
        fetch(`/admin/courses/${courseId}/delete`, { 
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                location.reload();
            } else {
                alert('Error: ' + data.message);
            }
        })
        .catch(error => {
            alert('Network error. Please try again.');
            console.error('Error:', error);
        });
    }
}
</script>

{% endblock %}'''

# Write the file
os.makedirs('templates/admin', exist_ok=True)
with open('templates/admin/courses.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print('✅ courses.html updated successfully!')
print('Now restart your app and check the Courses page!')