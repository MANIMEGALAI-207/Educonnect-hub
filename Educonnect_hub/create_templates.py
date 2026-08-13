import os

# Create student jitsi_class.html
student_jitsi = '''{% extends "base.html" %}
{% block title %}Join Live Class{% endblock %}
{% block extra_css %}
<style>
    #jitsi-container {
        height: 75vh;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 20px rgba(0,0,0,0.15);
    }
    .class-info {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        padding: 15px 20px;
        border-radius: 12px;
        margin-bottom: 15px;
    }
</style>
{% endblock %}

{% block content %}
<div class="container-fluid">
    <div class="class-info">
        <div class="row align-items-center">
            <div class="col-md-8">
                <h4><i class="fas fa-video"></i> Live Class</h4>
                <p class="mb-0">
                    <strong>Topic:</strong> {{ session.topic }}
                    <br>
                    <strong>Course:</strong> {{ session.batch.course.title }}
                </p>
            </div>
            <div class="col-md-4 text-md-end">
                <span class="badge bg-danger"><i class="fas fa-circle"></i> LIVE</span>
            </div>
        </div>
    </div>
    <div id="jitsi-container"></div>
    <div class="text-center mt-3">
        <button class="btn btn-danger" onclick="leaveClass()">
            <i class="fas fa-sign-out-alt"></i> Leave Class
        </button>
    </div>
</div>
<script src='https://meet.jit.si/external_api.js'></script>
<script>
    function initJitsi() {
        const domain = 'meet.jit.si';
        const options = {
            roomName: '{{ room_name }}',
            width: '100%',
            height: '100%',
            parentNode: document.getElementById('jitsi-container'),
            userInfo: { displayName: '{{ current_user.name }}' },
            configOverwrite: {
                enableWelcomePage: false,
                disableDeepLinking: true,
                prejoinPageEnabled: false,
                startWithAudioMuted: true,
                startWithVideoMuted: true
            }
        };
        const api = new JitsiMeetExternalAPI(domain, options);
        api.addEventListener('videoConferenceLeft', () => {
            window.location.href = '{{ url_for("student_dashboard") }}';
        });
        return api;
    }
    function leaveClass() {
        if (confirm('Leave the class?')) {
            window.location.href = '{{ url_for("student_dashboard") }}';
        }
    }
    document.addEventListener('DOMContentLoaded', initJitsi);
</script>
{% endblock %}'''

# Create trainer jitsi_class.html
trainer_jitsi = '''{% extends "base.html" %}
{% block title %}Live Class{% endblock %}
{% block extra_css %}
<style>
    #jitsi-container {
        height: 75vh;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 20px rgba(0,0,0,0.15);
    }
    .class-info {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px 20px;
        border-radius: 12px;
        margin-bottom: 15px;
    }
</style>
{% endblock %}

{% block content %}
<div class="container-fluid">
    <div class="class-info">
        <div class="row align-items-center">
            <div class="col-md-8">
                <h4><i class="fas fa-video"></i> {{ course.title }}</h4>
                <small>{{ batch.batch_name }} - {{ session.topic }}</small>
            </div>
            <div class="col-md-4 text-md-end">
                <span class="badge bg-danger"><i class="fas fa-circle"></i> LIVE</span>
            </div>
        </div>
    </div>
    <div id="jitsi-container"></div>
    <div class="text-center mt-3">
        <button class="btn btn-success" onclick="copyLink()">
            <i class="fas fa-copy"></i> Copy Class Link
        </button>
        <button class="btn btn-danger" onclick="endClass()">
            <i class="fas fa-phone-slash"></i> End Class
        </button>
    </div>
    <div class="alert alert-info mt-3">
        <strong>Class Link:</strong>
        <code id="classLink">{{ session.meeting_link }}</code>
        <button class="btn btn-sm btn-outline-primary" onclick="copyLink()">
            <i class="fas fa-copy"></i> Copy
        </button>
    </div>
</div>
<script src='https://meet.jit.si/external_api.js'></script>
<script>
    function initJitsi() {
        const domain = 'meet.jit.si';
        const options = {
            roomName: '{{ room_name }}',
            width: '100%',
            height: '100%',
            parentNode: document.getElementById('jitsi-container'),
            userInfo: { displayName: '{{ current_user.name }} (Trainer)' },
            configOverwrite: {
                enableWelcomePage: false,
                disableDeepLinking: true,
                prejoinPageEnabled: false
            }
        };
        const api = new JitsiMeetExternalAPI(domain, options);
        api.addEventListener('videoConferenceLeft', () => {
            if (confirm('End the class?')) {
                endClass();
            }
        });
        return api;
    }
    function copyLink() {
        const link = document.getElementById('classLink').textContent;
        navigator.clipboard.writeText(link).then(() => {
            alert('✅ Class link copied!');
        });
    }
    function endClass() {
        if (confirm('End this class?')) {
            fetch('{{ url_for("end_jitsi_class", session_id=session.id) }}', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' }
            }).then(() => {
                window.location.href = '{{ url_for("trainer_dashboard") }}';
            });
        }
    }
    document.addEventListener('DOMContentLoaded', initJitsi);
</script>
{% endblock %}'''

# Create folders if they don't exist
os.makedirs('templates/student', exist_ok=True)
os.makedirs('templates/trainer', exist_ok=True)

# Write files
with open('templates/student/jitsi_class.html', 'w', encoding='utf-8') as f:
    f.write(student_jitsi)
print('✅ Created: templates/student/jitsi_class.html')

with open('templates/trainer/jitsi_class.html', 'w', encoding='utf-8') as f:
    f.write(trainer_jitsi)
print('✅ Created: templates/trainer/jitsi_class.html')

print('\n🎉 All templates created successfully!')
print('📁 Now restart your app: python app.py')