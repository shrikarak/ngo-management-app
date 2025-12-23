from flask import Blueprint, render_template
from flask_login import login_required
from .models import Project, Volunteer, Donation

routes_bp = Blueprint('routes', __name__)

@routes_bp.route('/')
def index():
    return render_template('index.html')

@routes_bp.route('/dashboard')
@login_required
def dashboard():
    # These are placeholders for the actual data
    stats = {'total_projects': 5, 'total_donations': 10000, 'total_volunteers': 20}
    recent_activities = [
        {'description': 'New donation of $50 received.', 'timestamp': '2025-12-23 11:00 AM'},
        {'description': 'New volunteer registered.', 'timestamp': '2025-12-22 04:00 PM'}
    ]
    return render_template('dashboard.html', stats=stats, recent_activities=recent_activities)

@routes_bp.route('/projects')
def projects():
    projects = Project.get_all()
    return render_template('projects.html', projects=projects)

@routes_bp.route('/volunteers')
def volunteers():
    volunteers = Volunteer.get_all()
    return render_template('volunteers.html', volunteers=volunteers)

@routes_bp.route('/donations')
def donations():
    donation_history = Donation.get_all()
    return render_template('donations.html', donation_history=donation_history)

@routes_bp.route('/reports')
@login_required
def reports():
    return render_template('reports.html')

@routes_bp.route('/generate_report/<report_type>')
@login_required
def generate_report(report_type):
    # This is a placeholder for the report generation functionality
    return f"This will generate the {report_type} report."
