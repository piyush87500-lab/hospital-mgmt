from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models import Doctor
from app import db

doctors_bp = Blueprint('doctors', __name__, url_prefix='/doctors')


@doctors_bp.route('/')
@login_required
def index():
    doctors = Doctor.query.filter_by(is_active=True).order_by(Doctor.specialization).all()
    return render_template('doctors/index.html', doctors=doctors)


@doctors_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new():
    if current_user.role not in ('admin',):
        flash('Only admins can add doctors.', 'danger')
        return redirect(url_for('doctors.index'))

    if request.method == 'POST':
        doctor = Doctor(
            first_name=request.form['first_name'],
            last_name=request.form['last_name'],
            specialization=request.form['specialization'],
            phone=request.form.get('phone'),
            email=request.form.get('email'),
            license_number=request.form.get('license_number'),
            available_days=request.form.get('available_days'),
        )
        db.session.add(doctor)
        db.session.commit()
        flash('Doctor added successfully.', 'success')
        return redirect(url_for('doctors.index'))
    return render_template('doctors/form.html', doctor=None)


@doctors_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit(id):
    doctor = Doctor.query.get_or_404(id)
    if request.method == 'POST':
        doctor.first_name = request.form['first_name']
        doctor.last_name = request.form['last_name']
        doctor.specialization = request.form['specialization']
        doctor.phone = request.form.get('phone')
        doctor.email = request.form.get('email')
        doctor.license_number = request.form.get('license_number')
        doctor.available_days = request.form.get('available_days')
        db.session.commit()
        flash('Doctor updated successfully.', 'success')
        return redirect(url_for('doctors.index'))
    return render_template('doctors/form.html', doctor=doctor)


@doctors_bp.route('/<int:id>/deactivate', methods=['POST'])
@login_required
def deactivate(id):
    if current_user.role != 'admin':
        flash('Permission denied.', 'danger')
        return redirect(url_for('doctors.index'))
    doctor = Doctor.query.get_or_404(id)
    doctor.is_active = False
    db.session.commit()
    flash(f'{doctor.full_name} deactivated.', 'info')
    return redirect(url_for('doctors.index'))
