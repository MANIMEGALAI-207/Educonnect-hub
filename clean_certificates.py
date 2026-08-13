# clean_certificates.py - Run this to clean everything
from app import app, db, Certificate, Enrollment
import os
import shutil

with app.app_context():
    print("🧹 Cleaning Certificates...")
    
    # 1. Delete certificate records from database
    cert_count = Certificate.query.count()
    Certificate.query.delete()
    db.session.commit()
    print(f"✅ Deleted {cert_count} certificate records")
    
    # 2. Reset enrollment certificate_generated
    enrollments = Enrollment.query.all()
    reset_count = 0
    for e in enrollments:
        if e.certificate_generated:
            e.certificate_generated = False
            reset_count += 1
    db.session.commit()
    print(f"✅ Reset {reset_count} enrollment certificate statuses")
    
    # 3. Delete PDF files
    cert_dir = 'static/certificates'
    if os.path.exists(cert_dir):
        files = os.listdir(cert_dir)
        pdf_count = 0
        for f in files:
            if f.endswith('.pdf'):
                os.remove(os.path.join(cert_dir, f))
                pdf_count += 1
        print(f"✅ Deleted {pdf_count} certificate PDF files")
    
    print("\n🎉 All certificates cleaned successfully!")