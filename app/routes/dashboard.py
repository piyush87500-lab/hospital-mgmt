from flask import Blueprint, render_template
from flask_login import login_required
from app.models import Patient, Doctor, Appointment, Prescription
from datetime import datetime, date

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
@login_required
def index():
    today = date.today()
    stats = {
        'total_patients': Patient.query.count(),
        'total_doctors': Doctor.query.filter_by(is_active=True).count(),
        'todays_appointments': Appointment.query.filter(
            db.func.date(Appointment.appointment_date) == today
        ).count(),
        'total_prescriptions': Prescription.query.count(),
    }

    recent_appointments = Appointment.query.order_by(
        Appointment.appointment_date.desc()
    ).limit(5).all()

    upcoming_appointments = Appointment.query.filter(
        Appointment.appointment_date >= datetime.now(),
        Appointment.status == 'scheduled'
    ).order_by(Appointment.appointment_date.asc()).limit(5).all()

    return render_template(
        'dashboard/index.html',
        stats=stats,
        recent_appointments=recent_appointments,
        upcoming_appointments=upcoming_appointments,
        today=today
    )


from app import db
