# creative_certificate_fixed.py
from app import app, db, User, Enrollment
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch
import os
from datetime import datetime

with app.app_context():
    print("\n🎓 GENERATING CREATIVE CERTIFICATES")
    print("="*60)
    
    cert_dir = 'static/certificates'
    os.makedirs(cert_dir, exist_ok=True)
    
    # Delete old certificates
    for f in os.listdir(cert_dir):
        if f.endswith('.pdf'):
            os.remove(os.path.join(cert_dir, f))
    print("✅ Old certificates deleted\n")
    
    students = User.query.filter_by(role='student').all()
    total = 0
    
    for student in students:
        print(f"👤 {student.name}")
        enrollments = Enrollment.query.filter_by(student_id=student.id).all()
        
        for enrollment in enrollments:
            course = enrollment.course
            filename = f"certificate_{student.id}_{course.id}_{datetime.now().strftime('%Y%m%d')}.pdf"
            filepath = os.path.join(cert_dir, filename)
            
            # Create certificate
            c = canvas.Canvas(filepath, pagesize=landscape(A4))
            width, height = landscape(A4)
            
            # === BACKGROUND ===
            c.setFillColor(HexColor('#f0f4ff'))
            c.rect(0, 0, width, height, fill=1, stroke=0)
            
            # === BORDERS ===
            # Outer border - Gold
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(8)
            c.rect(40, 40, width-80, height-80)
            
            # Second border - Dark Blue
            c.setStrokeColor(HexColor('#1a237e'))
            c.setLineWidth(2)
            c.rect(55, 55, width-110, height-110)
            
            # Inner border - Gold dotted (FIXED)
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(1)
            c.setDash(5, 5)  # ✅ Fixed: 5 dash, 5 gap
            c.rect(70, 70, width-140, height-140)
            c.setDash()  # ✅ Reset to solid line
            
            # === CORNER DECORATIONS ===
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(3)
            # Top-left
            c.line(45, height-45, 85, height-45)
            c.line(45, height-45, 45, height-85)
            # Top-right
            c.line(width-45, height-45, width-85, height-45)
            c.line(width-45, height-45, width-45, height-85)
            # Bottom-left
            c.line(45, 45, 85, 45)
            c.line(45, 45, 45, 85)
            # Bottom-right
            c.line(width-45, 45, width-85, 45)
            c.line(width-45, 45, width-45, 85)
            
            # === DECORATIVE LINES ===
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(2)
            c.line(80, 180, width-80, 180)
            c.line(80, height-180, width-80, height-180)
            
            # === HEADER ===
            # Title 1 - EduConnect Hub
            c.setFillColor(HexColor('#1a237e'))
            c.setFont("Helvetica-Bold", 44)
            c.drawCentredString(width/2, height-95, "EduConnect Hub")
            
            # Title 2 - Online Education Platform
            c.setFillColor(HexColor('#c9a84c'))
            c.setFont("Helvetica", 14)
            c.drawCentredString(width/2, height-125, "Online Education Platform With Role-Based Access")
            
            # Certificate Title
            c.setFillColor(HexColor('#1a237e'))
            c.setFont("Helvetica-Bold", 30)
            c.drawCentredString(width/2, height-180, "CERTIFICATE OF COMPLETION")
            
            # Decorative stars
            c.setFillColor(HexColor('#c9a84c'))
            c.setFont("Helvetica", 18)
            c.drawCentredString(width/2, height-205, "✦ ✦ ✦ ✦ ✦ ✦ ✦")
            
            # === BODY ===
            # This certifies that
            c.setFillColor(HexColor('#333333'))
            c.setFont("Helvetica", 18)
            c.drawCentredString(width/2, height-255, "This certifies that")
            
            # Student Name
            c.setFillColor(HexColor('#1a237e'))
            c.setFont("Helvetica-Bold", 36)
            c.drawCentredString(width/2, height-305, student.name.upper())
            
            # Underline
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(2)
            name_width = len(student.name) * 12
            c.line(width/2 - name_width, height-315, width/2 + name_width, height-315)
            
            # has successfully completed
            c.setFillColor(HexColor('#333333'))
            c.setFont("Helvetica", 18)
            c.drawCentredString(width/2, height-360, "has successfully completed")
            
            # Course Name
            c.setFillColor(HexColor('#c9a84c'))
            c.setFont("Helvetica-Bold", 28)
            c.drawCentredString(width/2, height-405, "✦ " + course.title + " ✦")
            
            # Progress
            c.setFillColor(HexColor('#1a237e'))
            c.setFont("Helvetica-Bold", 16)
            c.drawCentredString(width/2, height-445, "with 100% progress")
            
            # === FOOTER ===
            # Date
            c.setFillColor(HexColor('#555555'))
            c.setFont("Helvetica", 14)
            c.drawCentredString(width/2, 150, f"Date: {datetime.now().strftime('%B %d, %Y')}")
            
            # Left - Generated by
            c.setStrokeColor(HexColor('#1a237e'))
            c.setLineWidth(1)
            c.line(100, 110, 250, 110)
            c.setFillColor(HexColor('#555555'))
            c.setFont("Helvetica", 10)
            c.drawCentredString(175, 95, "Generated by EduConnect Hub")
            
            # Right - Student Name
            c.setStrokeColor(HexColor('#1a237e'))
            c.setLineWidth(1)
            c.line(width-250, 110, width-100, 110)
            c.setFillColor(HexColor('#555555'))
            c.setFont("Helvetica", 10)
            c.drawCentredString(width-175, 95, student.name)
            
            # Bottom decorative line
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(2)
            c.line(150, 130, width-150, 130)
            
            # Footer text
            c.setFillColor(HexColor('#888888'))
            c.setFont("Helvetica", 8)
            c.drawCentredString(width/2, 55, "This certificate is awarded to recognize the successful completion of the course")
            c.drawCentredString(width/2, 38, "© 2026 EduConnect Hub - All Rights Reserved")
            
            # Certificate ID
            c.setFillColor(HexColor('#aaaaaa'))
            c.setFont("Helvetica", 7)
            cert_id = f"ECH-{student.id:04d}-{course.id:04d}-{datetime.now().strftime('%Y%m%d')}"
            c.drawCentredString(width/2, 20, f"Certificate ID: {cert_id}")
            
            c.save()
            
            print(f"  ✅ {course.title}")
            total += 1
            
            enrollment.certificate_generated = True
            db.session.add(enrollment)
    
    db.session.commit()
    print("\n" + "="*60)
    print(f"✅ Total certificates generated: {total}")
    print(f"📁 Location: static/certificates/")