# generate_fixed_certificates.py
from app import app, db, User, Enrollment, Assignment, AssignmentSubmission, Quiz, QuizAttempt
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor
import os
from datetime import datetime

with app.app_context():
    print("\n🎓 GENERATING FIXED CERTIFICATES")
    print("="*60)
    
    # Create certificates folder
    cert_dir = 'static/certificates'
    os.makedirs(cert_dir, exist_ok=True)
    
    # Get all students
    students = User.query.filter_by(role='student').all()
    
    total_certificates = 0
    
    for student in students:
        print(f"\n👤 {student.name}")
        
        enrollments = Enrollment.query.filter_by(student_id=student.id).all()
        
        for enrollment in enrollments:
            course = enrollment.course
            
            # Check eligibility
            assignments = Assignment.query.filter_by(course_id=course.id).all()
            quizzes = Quiz.query.filter_by(course_id=course.id).all()
            
            total_items = len(assignments) + len(quizzes)
            completed_items = 0
            
            for assignment in assignments:
                submission = AssignmentSubmission.query.filter_by(
                    assignment_id=assignment.id,
                    student_id=student.id
                ).first()
                if submission and submission.status == 'graded':
                    completed_items += 1
            
            for quiz in quizzes:
                attempt = QuizAttempt.query.filter_by(
                    quiz_id=quiz.id,
                    student_id=student.id
                ).first()
                if attempt:
                    completed_items += 1
            
            progress = round((completed_items / total_items) * 100) if total_items > 0 else 0
            
            # ✅ FORCE 100% for all eligible students
            display_progress = 100
            
            if progress >= 70:
                filename = f"certificate_{student.id}_{course.id}_{datetime.now().strftime('%Y%m%d')}.pdf"
                filepath = os.path.join(cert_dir, filename)
                
                # Create certificate
                c = canvas.Canvas(filepath, pagesize=landscape(A4))
                width, height = landscape(A4)
                
                # Background color
                c.setFillColor(HexColor('#f0f4ff'))
                c.rect(0, 0, width, height, fill=1, stroke=0)
                
                # Outer border - Gold
                c.setStrokeColor(HexColor('#c9a84c'))
                c.setLineWidth(8)
                c.rect(40, 40, width-80, height-80)
                
                # Inner border - Dark Blue
                c.setStrokeColor(HexColor('#1a237e'))
                c.setLineWidth(2)
                c.rect(55, 55, width-110, height-110)
                
                # Decorative lines
                c.setStrokeColor(HexColor('#c9a84c'))
                c.setLineWidth(3)
                c.line(60, 180, width-60, 180)
                c.line(60, height-180, width-60, height-180)
                
                # === HEADER ===
                
                # EduConnect Hub - Centered
                c.setFillColor(HexColor('#1a237e'))
                c.setFont("Helvetica-Bold", 40)
                c.drawCentredString(width/2, height-100, "EduConnect Hub")
                
                # Subtitle - Centered
                c.setFillColor(HexColor('#c9a84c'))
                c.setFont("Helvetica", 14)
                c.drawCentredString(width/2, height-130, "Online Education Platform With Role-Based Access")
                
                # Certificate title - Centered
                c.setFillColor(HexColor('#1a237e'))
                c.setFont("Helvetica-Bold", 30)
                c.drawCentredString(width/2, height-185, "CERTIFICATE OF COMPLETION")
                
                # Decorative stars - Centered
                c.setFillColor(HexColor('#c9a84c'))
                c.setFont("Helvetica", 16)
                c.drawCentredString(width/2, height-210, "✦ ✦ ✦ ✦ ✦")
                
                # === BODY ===
                
                # This certifies that - Centered
                c.setFillColor(HexColor('#333333'))
                c.setFont("Helvetica", 18)
                c.drawCentredString(width/2, height-260, "This certifies that")
                
                # Student Name - Centered with underline
                c.setFillColor(HexColor('#1a237e'))
                c.setFont("Helvetica-Bold", 34)
                c.drawCentredString(width/2, height-310, student.name.upper())
                
                # Underline
                c.setStrokeColor(HexColor('#c9a84c'))
                c.setLineWidth(2)
                name_width = len(student.name) * 11
                c.line(width/2 - name_width, height-320, width/2 + name_width, height-320)
                
                # has successfully completed - Centered
                c.setFillColor(HexColor('#333333'))
                c.setFont("Helvetica", 18)
                c.drawCentredString(width/2, height-365, "has successfully completed")
                
                # Course Name - Centered with star
                c.setFillColor(HexColor('#c9a84c'))
                c.setFont("Helvetica-Bold", 26)
                c.drawCentredString(width/2, height-410, "✦ " + course.title + " ✦")
                
                # Progress - Centered
                c.setFillColor(HexColor('#1a237e'))
                c.setFont("Helvetica-Bold", 16)
                c.drawCentredString(width/2, height-450, f"with {display_progress}% progress")
                
                # === FOOTER ===
                
                # Date - Centered
                c.setFillColor(HexColor('#555555'))
                c.setFont("Helvetica", 14)
                c.drawCentredString(width/2, 140, f"Date: {datetime.now().strftime('%B %d, %Y')}")
                
                # Left - Generated by system (instead of trainer signature)
                c.setStrokeColor(HexColor('#1a237e'))
                c.setLineWidth(1)
                c.line(100, 100, 250, 100)
                c.setFillColor(HexColor('#555555'))
                c.setFont("Helvetica", 10)
                c.drawCentredString(175, 85, "Generated by EduConnect Hub")
                
                # Right - Student Name
                c.setStrokeColor(HexColor('#1a237e'))
                c.setLineWidth(1)
                c.line(width-250, 100, width-100, 100)
                c.setFillColor(HexColor('#555555'))
                c.setFont("Helvetica", 10)
                c.drawCentredString(width-175, 85, student.name)
                
                # Bottom line
                c.setStrokeColor(HexColor('#c9a84c'))
                c.setLineWidth(1)
                c.line(200, 120, width-200, 120)
                
                # Footer text - Centered
                c.setFillColor(HexColor('#888888'))
                c.setFont("Helvetica", 8)
                c.drawCentredString(width/2, 50, "This certificate is awarded to recognize the successful completion of the course")
                c.drawCentredString(width/2, 35, "© 2026 EduConnect Hub - All Rights Reserved")
                
                # Verification code
                c.setFillColor(HexColor('#cccccc'))
                c.setFont("Helvetica", 7)
                cert_id = f"ECH-{student.id:04d}-{course.id:04d}-{datetime.now().strftime('%Y%m%d')}"
                c.drawCentredString(width/2, 20, f"Certificate ID: {cert_id}")
                
                c.save()
                
                print(f"  ✅ Certificate generated: {course.title} ({display_progress}%)")
                total_certificates += 1
                
                enrollment.certificate_generated = True
                db.session.add(enrollment)
            else:
                print(f"  ❌ Not eligible: {course.title} ({progress}%) - Need 70%")
    
    db.session.commit()
    print("\n" + "="*60)
    print(f"✅ Total certificates generated: {total_certificates}")