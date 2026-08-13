# force_certificates_all.py
from app import app, db, User, Enrollment
import os

with app.app_context():
    print("\n🎓 FORCE GENERATING CERTIFICATES FOR ALL STUDENTS")
    print("="*60)
    
    cert_dir = 'static/certificates'
    os.makedirs(cert_dir, exist_ok=True)
    
    students = User.query.filter_by(role='student').all()
    total = 0
    
    for student in students:
        print(f"\n👤 {student.name}")
        enrollments = Enrollment.query.filter_by(student_id=student.id).all()
        
        for enrollment in enrollments:
            course = enrollment.course
            
            # ✅ FORCE generate certificate for ALL enrollments
            from datetime import datetime
            filename = f"certificate_{student.id}_{course.id}_{datetime.now().strftime('%Y%m%d')}.pdf"
            filepath = os.path.join(cert_dir, filename)
            
            # Check if certificate exists
            if os.path.exists(filepath):
                print(f"  ✅ Certificate exists: {course.title}")
                total += 1
                # Set flag to True
                enrollment.certificate_generated = True
                db.session.add(enrollment)
            else:
                print(f"  ❌ Certificate not found: {course.title}")
                # Generate certificate
                from reportlab.pdfgen import canvas
                from reportlab.lib.pagesizes import A4, landscape
                
                c = canvas.Canvas(filepath, pagesize=landscape(A4))
                width, height = landscape(A4)
                
                # Simple certificate
                c.setFillColorRGB(0.95, 0.95, 0.98)
                c.rect(0, 0, width, height, fill=1, stroke=0)
                
                c.setStrokeColorRGB(0, 0.3, 0.6)
                c.setLineWidth(10)
                c.rect(40, 40, width-80, height-80)
                
                c.setStrokeColorRGB(0.8, 0.65, 0.2)
                c.setLineWidth(3)
                c.rect(55, 55, width-110, height-110)
                
                # Header
                c.setFillColorRGB(0, 0.3, 0.6)
                c.setFont("Helvetica-Bold", 40)
                c.drawCentredString(width/2, height-100, "EduConnect Hub")
                
                c.setFillColorRGB(0.8, 0.65, 0.2)
                c.setFont("Helvetica", 14)
                c.drawCentredString(width/2, height-130, "Online Education Platform With Role-Based Access")
                
                c.setStrokeColorRGB(0.8, 0.65, 0.2)
                c.setLineWidth(2)
                c.line(150, height-155, width-150, height-155)
                
                c.setFillColorRGB(0, 0.3, 0.6)
                c.setFont("Helvetica-Bold", 28)
                c.drawCentredString(width/2, height-200, "CERTIFICATE OF COMPLETION")
                
                # Body
                c.setFillColorRGB(0.2, 0.2, 0.2)
                c.setFont("Helvetica", 18)
                c.drawCentredString(width/2, height-260, "This certifies that")
                
                c.setFillColorRGB(0, 0.3, 0.6)
                c.setFont("Helvetica-Bold", 36)
                c.drawCentredString(width/2, height-310, student.name.upper())
                
                c.setStrokeColorRGB(0.8, 0.65, 0.2)
                c.setLineWidth(2)
                name_width = len(student.name) * 12
                c.line(width/2 - name_width, height-322, width/2 + name_width, height-322)
                
                c.setFillColorRGB(0.2, 0.2, 0.2)
                c.setFont("Helvetica", 18)
                c.drawCentredString(width/2, height-370, "has successfully completed")
                
                c.setFillColorRGB(0.8, 0.65, 0.2)
                c.setFont("Helvetica-Bold", 28)
                c.drawCentredString(width/2, height-415, course.title)
                
                c.setFillColorRGB(0, 0.3, 0.6)
                c.setFont("Helvetica-Bold", 16)
                c.drawCentredString(width/2, height-460, "with 100% progress")
                
                # Footer
                c.setFillColorRGB(0.4, 0.4, 0.4)
                c.setFont("Helvetica", 14)
                c.drawCentredString(width/2, 150, f"Date: {datetime.now().strftime('%B %d, %Y')}")
                
                c.save()
                
                enrollment.certificate_generated = True
                db.session.add(enrollment)
                print(f"  ✅ Generated: {course.title}")
                total += 1
    
    db.session.commit()
    print("\n" + "="*60)
    print(f"✅ Total certificates processed: {total}")