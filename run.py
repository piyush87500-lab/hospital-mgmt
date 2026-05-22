from app import create_app, db
from app.models import User, Patient, Doctor, Appointment, Prescription, Medicine

app = create_app()


@app.shell_context_processor
def make_shell_context():
    return dict(db=db, User=User, Patient=Patient, Doctor=Doctor,
                Appointment=Appointment, Prescription=Prescription, Medicine=Medicine)


@app.cli.command('create_admin')
def create_admin():
    """Create a default admin user. Run: flask create_admin"""
    if User.query.filter_by(username='admin').first():
        print('Admin user already exists.')
        return
    admin = User(username='admin', email='admin@hospital.com', role='admin')
    admin.set_password('Admin@1234')
    db.session.add(admin)
    db.session.commit()
    print('Admin created. Username: admin | Password: Admin@1234')


if __name__ == '__main__':
    app.run(debug=False)
