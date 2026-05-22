from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.models import Patient
from app import db
from datetime import datetime

patients_bp = Blueprint('patients', __name__, url_prefix='/patients')


@patients_bp.route('/')
@login_required
def index():
    search = request.args.get('search', '')
    query = Patient.query
    if search:
        query = query.filter(
            (Patient.first_name.ilike(f'%{search}%')) |
            (Patient.last_name.ilike(f'%{search}%')) |
            (Patient.phone.ilike(f'%{search}%'))
        )
    patients = query.order_by(Patient.registered_at.desc()).all()
    return render_template('patients/index.html', patients=patients, search=search)


@patients_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new():
    if request.method == 'POST':
        patient = Patient(
            first_name=request.form['first_name'],
            last_name=request.form['last_name'],
            date_of_birth=datetime.strptime(request.form['date_of_birth'], '%Y-%m-%d').date(),
            gender=request.form['gender'],
            phone=request.form.get('phone'),
            email=request.form.get('email'),
            address=request.form.get('address'),
            blood_group=request.form.get('blood_group'),
            emergency_contact=request.form.get('emergency_contact'),
        )
        db.session.add(patient)
        db.session.commit()
        flash('Patient registered successfully.', 'success')
        return redirect(url_for('patients.detail', id=patient.id))
    return render_template('patients/form.html', patient=None)


@patients_bp.route('/<int:id>')
@login_required
def detail(id):
    patient = Patient.query.get_or_404(id)
    return render_template('patients/detail.html', patient=patient)


@patients_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    patient = Patient.query.get_or_404(id)
    if request.method == 'POST':
        patient.first_name = request.form['first_name']
        patient.last_name = request.form['last_name']
        patient.date_of_birth = datetime.strptime(request.form['date_of_birth'], '%Y-%m-%d').date()
        patient.gender = request.form['gender']
        patient.phone = request.form.get('phone')
        patient.email = request.form.get('email')
        patient.address = request.form.get('address')
        patient.blood_group = request.form.get('blood_group')
        patient.emergency_contact = request.form.get('emergency_contact')
        db.session.commit()
        flash('Patient updated successfully.', 'success')
        return redirect(url_for('patients.detail', id=patient.id))
    return render_template('patients/form.html', patient=patient)


@patients_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    patient = Patient.query.get_or_404(id)
    db.session.delete(patient)
    db.session.commit()
    flash('Patient record deleted.', 'success')
    return redirect(url_for('patients.index'))
