import os

# Create the trainer create_course.html file
create_course_html = '''{% extends "base.html" %}
{% block title %}Create Course{% endblock %}
{% block content %}

<div class="row justify-content-center">
    <div class="col-md-8">
        <div class="card shadow">
            <div class="card-header bg-primary text-white">
                <h4 class="mb-0"><i class="fas fa-plus-circle"></i> Create New Course</h4>
            </div>
            <div class="card-body">
                <form method="POST">
                    <div class="mb-3">
                        <label for="title" class="form-label">Course Title <span class="text-danger">*</span></label>
                        <input type="text" class="form-control" id="title" name="title" placeholder="e.g., Python Programming Basics" required>
                    </div>

                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label for="category" class="form-label">Category <span class="text-danger">*</span></label>
                            <input type="text" class="form-control" id="category" name="category" placeholder="e.g., Programming, Design" required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="price" class="form-label">Price (₹) <span class="text-danger">*</span></label>
                            <input type="number" step="0.01" class="form-control" id="price" name="price" placeholder="0" value="0" required>
                        </div>
                    </div>

                    <div class="mb-3">
                        <label for="description" class="form-label">Description <span class="text-danger">*</span></label>
                        <textarea class="form-control" id="description" name="description" rows="5" placeholder="Describe what students will learn..." required></textarea>
                    </div>

                    <div class="alert alert-info">
                        <i class="fas fa-info-circle"></i> 
                        <strong>Note:</strong> Your course will be submitted for admin approval before it goes live. You'll be notified once approved.
                    </div>

                    <div class="d-grid gap-2 d-md-flex justify-content-md-end">
                        <a href="{{ url_for('trainer_dashboard') }}" class="btn btn-secondary me-md-2">
                            <i class="fas fa-times"></i> Cancel
                        </a>
                        <button type="submit" class="btn btn-success">
                            <i class="fas fa-save"></i> Create Course
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>

<!-- Quick Tips -->
<div class="row mt-4">
    <div class="col-md-8 mx-auto">
        <div class="card">
            <div class="card-header bg-light">
                <i class="fas fa-lightbulb text-warning"></i> Tips for a Great Course
            </div>
            <div class="card-body">
                <ul class="list-unstyled">
                    <li><i class="fas fa-check-circle text-success"></i> Use a clear, descriptive title</li>
                    <li><i class="fas fa-check-circle text-success"></i> Add a detailed description with learning outcomes</li>
                    <li><i class="fas fa-check-circle text-success"></i> Set a reasonable price based on course value</li>
                    <li><i class="fas fa-check-circle text-success"></i> Choose the right category for better visibility</li>
                </ul>
            </div>
        </div>
    </div>
</div>

{% endblock %}'''

# Write the file
os.makedirs('templates/trainer', exist_ok=True)
with open('templates/trainer/create_course.html', 'w', encoding='utf-8') as f:
    f.write(create_course_html)

print('✅ create_course.html updated successfully!')