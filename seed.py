"""
Run once to seed the database with sample data.
Usage: python seed.py
"""
from app import create_app, db
from app.models import User, Patient, Doctor
from datetime import date

app = create_app()

with app.app_context():
    db.create_all()

    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', email='admin@hospital.com', role='admin')
        admin.set_password('Admin@1234')
        db.session.add(admin)

    if not User.query.filter_by(username='receptionist').first():
        rec = User(username='receptionist', email='rec@hospital.com', role='receptionist')
        rec.set_password('Rec@1234')
        db.session.add(rec)

    if not Doctor.query.first():
        doctors = [
            Doctor(first_name='Ananya', last_name='Sharma', specialization='Cardiology',
                   phone='9876543210', email='ananya@hospital.com', license_number='DL-001', available_days='Mon, Wed, Fri'),
            Doctor(first_name='Rajesh', last_name='Verma', specialization='Neurology',
                   phone='9876543211', email='rajesh@hospital.com', license_number='DL-002', available_days='Tue, Thu'),
            Doctor(first_name='Priya', last_name='Nair', specialization='Pediatrics',
                   phone='9876543212', email='priya@hospital.com', license_number='DL-003', available_days='Mon-Fri'),
        ]
        db.session.add_all(doctors)

    if not Patient.query.first():
        patients = [
            Patient(first_name='Arjun', last_name='Mehta', date_of_birth=date(1985, 4, 12),
                    gender='male', phone='9123456789', blood_group='O+', email='arjun@example.com'),
            Patient(first_name='Sunita', last_name='Patel', date_of_birth=date(1992, 8, 25),
                    gender='female', phone='9234567890', blood_group='A+', email='sunita@example.com'),
            Patient(first_name='Kiran', last_name='Rao', date_of_birth=date(2008, 1, 30),
                    gender='male', phone='9345678901', blood_group='B+'),
        ]
        db.session.add_all(patients)

    db.session.commit()
    print('Database seeded successfully.')
    print('Admin login — username: admin | password: Admin@1234')
    print('Receptionist login — username: receptionist | password: Rec@1234')
