from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models import Prescription, Medicine, Patient, Doctor
from app import db

prescriptions_bp = Blueprint('prescriptions', __name__, url_prefix='/prescriptions')


@prescriptions_bp.route('/')
@login_required
def index():
    prescriptions = Prescription.query.order_by(Prescription.issued_at.desc()).all()
    return render_template('prescriptions/index.html', prescriptions=prescriptions)


@prescriptions_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new():
    patients = Patient.query.order_by(Patient.last_name).all()
    doctors = Doctor.query.filter_by(is_active=True).order_by(Doctor.last_name).all()

    if request.method == 'POST':
        prescription = Prescription(
            patient_id=request.form['patient_id'],
            doctor_id=request.form['doctor_id'],
            diagnosis=request.form['diagnosis'],
            notes=request.form.get('notes'),
        )
        db.session.add(prescription)
        db.session.flush()

        medicine_names = request.form.getlist('medicine_name[]')
        dosages = request.form.getlist('dosage[]')
        frequencies = request.form.getlist('frequency[]')
        durations = request.form.getlist('duration[]')
        instructions_list = request.form.getlist('instructions[]')

        for i, name in enumerate(medicine_names):
            if name.strip():
                med = Medicine(
                    prescription_id=prescription.id,
                    name=name,
                    dosage=dosages[i] if i < len(dosages) else '',
                    frequency=frequencies[i] if i < len(frequencies) else '',
                    duration=durations[i] if i < len(durations) else '',
                    instructions=instructions_list[i] if i < len(instructions_list) else '',
                )
                db.session.add(med)

        db.session.commit()
        flash('Prescription created successfully.', 'success')
        return redirect(url_for('prescriptions.detail', id=prescription.id))

    return render_template('prescriptions/form.html', patients=patients, doctors=doctors)


@prescriptions_bp.route('/<int:id>')
@login_required
def detail(id):
    prescription = Prescription.query.get_or_404(id)
    return render_template('prescriptions/detail.html', prescription=prescription)


@prescriptions_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    prescription = Prescription.query.get_or_404(id)
    db.session.delete(prescription)
    db.session.commit()
    flash('Prescription deleted.', 'info')
    return redirect(url_for('prescriptions.index'))
