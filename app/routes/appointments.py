from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models import Appointment, Patient, Doctor
from app import db
from datetime import datetime

appointments_bp = Blueprint('appointments', __name__, url_prefix='/appointments')


@appointments_bp.route('/')
@login_required
def index():
    status_filter = request.args.get('status', '')
    query = Appointment.query
    if status_filter:
        query = query.filter_by(status=status_filter)
    appointments = query.order_by(Appointment.appointment_date.desc()).all()
    return render_template('appointments/index.html', appointments=appointments, status_filter=status_filter)


@appointments_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new():
    patients = Patient.query.order_by(Patient.last_name).all()
    doctors = Doctor.query.filter_by(is_active=True).order_by(Doctor.last_name).all()

    if request.method == 'POST':
        appt = Appointment(
            patient_id=request.form['patient_id'],
            doctor_id=request.form['doctor_id'],
            appointment_date=datetime.strptime(request.form['appointment_date'], '%Y-%m-%dT%H:%M'),
            reason=request.form.get('reason'),
            notes=request.form.get('notes'),
            created_by=current_user.id,
        )
        db.session.add(appt)
        db.session.commit()
        flash('Appointment scheduled successfully.', 'success')
        return redirect(url_for('appointments.index'))

    return render_template('appointments/form.html', patients=patients, doctors=doctors, appointment=None)


@appointments_bp.route('/<int:id>/status', methods=['POST'])
@login_required
def update_status(id):
    appt = Appointment.query.get_or_404(id)
    new_status = request.form.get('status')
    if new_status in ('scheduled', 'completed', 'cancelled', 'no_show'):
        appt.status = new_status
        appt.notes = request.form.get('notes', appt.notes)
        db.session.commit()
        flash('Appointment status updated.', 'success')
    return redirect(url_for('appointments.index'))


@appointments_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    appt = Appointment.query.get_or_404(id)
    db.session.delete(appt)
    db.session.commit()
    flash('Appointment deleted.', 'info')
    return redirect(url_for('appointments.index'))
