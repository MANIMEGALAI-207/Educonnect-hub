# force_large_certificate.py
from app import app, db, User, Enrollment
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.colors import HexColor
import os
from datetime import datetime

with app.app_context():
    print("\n🎓 FORCE GENERATING LARGE CERTIFICATES")
    print("="*60)
    
    cert_dir = 'static/certificates'
    os.makedirs(cert_dir, exist_ok=True)
    
    # Delete all old certificates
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
            
            c = canvas.Canvas(filepath, pagesize=landscape(A4))
            width, height = landscape(A4)
            
            # === FULL BACKGROUND ===
            c.setFillColor(HexColor('#f5f0eb'))
            c.rect(0, 0, width, height, fill=1, stroke=0)
            
            # === MULTIPLE BORDERS ===
            # Border 1 - Thick Gold
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(12)
            c.rect(30, 30, width-60, height-60)
            
            # Border 2 - Dark Blue
            c.setStrokeColor(HexColor('#1a237e'))
            c.setLineWidth(3)
            c.rect(45, 45, width-90, height-90)
            
            # Border 3 - Gold Dashed
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(2)
            c.setDash(8, 4)
            c.rect(60, 60, width-120, height-120)
            c.setDash()
            
            # Border 4 - Thin Gold
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(1)
            c.rect(75, 75, width-150, height-150)
            
            # === CORNER DECORATIONS ===
            def draw_corner(x, y, size=30):
                c.setStrokeColor(HexColor('#c9a84c'))
                c.setLineWidth(3)
                # Top-left corner
                c.line(x, y+size, x, y)
                c.line(x, y, x+size, y)
            
            # Four corners
            draw_corner(35, height-35)
            draw_corner(width-35, height-35)
            draw_corner(35, 35)
            draw_corner(width-35, 35)
            
            # === DECORATIVE LINES ===
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(2)
            c.line(100, 180, width-100, 180)
            c.line(100, height-180, width-100, height-180)
            
            # === HEADER SECTION ===
            # Main Title - EduConnect Hub
            c.setFillColor(HexColor('#1a237e'))
            c.setFont("Helvetica-Bold", 48)
            c.drawCentredString(width/2, height-95, "EduConnect Hub")
            
            # Subtitle
            c.setFillColor(HexColor('#c9a84c'))
            c.setFont("Helvetica", 16)
            c.drawCentredString(width/2, height-130, "Online Education Platform With Role-Based Access")
            
            # Certificate Title
            c.setFillColor(HexColor('#1a237e'))
            c.setFont("Helvetica-Bold", 32)
            c.drawCentredString(width/2, height-190, "CERTIFICATE OF COMPLETION")
            
            # Decorative Stars
            c.setFillColor(HexColor('#c9a84c'))
            c.setFont("Helvetica", 22)
            c.drawCentredString(width/2, height-220, "✦ ✦ ✦ ✦ ✦ ✦ ✦")
            
            # === BODY SECTION ===
            # This certifies that
            c.setFillColor(HexColor('#333333'))
            c.setFont("Helvetica", 20)
            c.drawCentredString(width/2, height-275, "This certifies that")
            
            # Student Name - Large
            c.setFillColor(HexColor('#1a237e'))
            c.setFont("Helvetica-Bold", 40)
            c.drawCentredString(width/2, height-330, student.name.upper())
            
            # Underline
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(3)
            name_width = len(student.name) * 14
            c.line(width/2 - name_width, height-342, width/2 + name_width, height-342)
            
            # has successfully completed
            c.setFillColor(HexColor('#333333'))
            c.setFont("Helvetica", 20)
            c.drawCentredString(width/2, height-395, "has successfully completed")
            
            # Course Name - Large
            c.setFillColor(HexColor('#c9a84c'))
            c.setFont("Helvetica-Bold", 30)
            c.drawCentredString(width/2, height-445, "✦ " + course.title + " ✦")
            
            # Progress
            c.setFillColor(HexColor('#1a237e'))
            c.setFont("Helvetica-Bold", 18)
            c.drawCentredString(width/2, height-490, "with 100% progress")
            
            # === FOOTER SECTION ===
            # Date
            c.setFillColor(HexColor('#555555'))
            c.setFont("Helvetica", 16)
            c.drawCentredString(width/2, 170, f"Date: {datetime.now().strftime('%B %d, %Y')}")
            
            # Left - Generated by
            c.setStrokeColor(HexColor('#1a237e'))
            c.setLineWidth(1)
            c.line(100, 120, 280, 120)
            c.setFillColor(HexColor('#555555'))
            c.setFont("Helvetica", 11)
            c.drawCentredString(190, 105, "Generated by EduConnect Hub")
            
            # Right - Student
            c.setStrokeColor(HexColor('#1a237e'))
            c.setLineWidth(1)
            c.line(width-280, 120, width-100, 120)
            c.setFillColor(HexColor('#555555'))
            c.setFont("Helvetica", 11)
            c.drawCentredString(width-190, 105, student.name)
            
            # Bottom line
            c.setStrokeColor(HexColor('#c9a84c'))
            c.setLineWidth(2)
            c.line(150, 145, width-150, 145)
            
            # Footer text
            c.setFillColor(HexColor('#888888'))
            c.setFont("Helvetica", 9)
            c.drawCentredString(width/2, 70, "This certificate is awarded to recognize the successful completion of the course")
            c.drawCentredString(width/2, 50, "© 2026 EduConnect Hub - All Rights Reserved")
            
            # Certificate ID
            c.setFillColor(HexColor('#aaaaaa'))
            c.setFont("Helvetica", 8)
            cert_id = f"ECH-{student.id:04d}-{course.id:04d}-{datetime.now().strftime('%Y%m%d')}"
            c.drawCentredString(width/2, 28, f"Certificate ID: {cert_id}")
            
            c.save()
            
            # Check file size
            size = os.path.getsize(filepath)
            print(f"  ✅ {course.title} ({size} bytes)")
            total += 1
            
            enrollment.certificate_generated = True
            db.session.add(enrollment)
    
    db.session.commit()
    print("\n" + "="*60)
    print(f"✅ Total certificates generated: {total}")
    print(f"📁 Location: static/certificates/")