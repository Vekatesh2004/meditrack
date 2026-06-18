from flask import render_template, request, redirect, url_for, flash, jsonify
from app.database import db
from app.models import Equipment, MaintenanceLog
from datetime import date


from flask import current_app as app


@app.route('/')
def dashboard():
    """Dashboard showing summary stats and overdue maintenance."""
    total_equipment = Equipment.query.count()
    active_count = Equipment.query.filter_by(status='Active').count()
    maintenance_count = Equipment.query.filter_by(status='Under Maintenance').count()
    decommissioned_count = Equipment.query.filter_by(status='Decommissioned').count()

    # Find overdue maintenance items
    today = date.today()
    overdue_logs = MaintenanceLog.query.filter(MaintenanceLog.next_due_date < today).all()

    return render_template('dashboard.html',
                           total_equipment=total_equipment,
                           active_count=active_count,
                           maintenance_count=maintenance_count,
                           decommissioned_count=decommissioned_count,
                           overdue_logs=overdue_logs,
                           today=today)


@app.route('/equipment')
def list_equipment():
    """List all equipment with optional filtering."""
    department = request.args.get('department', '')
    status = request.args.get('status', '')

    query = Equipment.query

    if department:
        query = query.filter_by(department=department)
    if status:
        query = query.filter_by(status=status)

    equipment_list = query.order_by(Equipment.equipment_name).all()

    # Get unique departments and statuses for filter dropdowns
    departments = db.session.query(Equipment.department).distinct().all()
    departments = [d[0] for d in departments]
    statuses = ['Active', 'Under Maintenance', 'Decommissioned']

    return render_template('equipment_list.html',
                           equipment_list=equipment_list,
                           departments=departments,
                           statuses=statuses,
                           selected_department=department,
                           selected_status=status)


@app.route('/equipment/add', methods=['GET', 'POST'])
def add_equipment():
    """Add new equipment."""
    if request.method == 'POST':
        try:
            new_equipment = Equipment(
                equipment_name=request.form['equipment_name'],
                serial_number=request.form['serial_number'],
                department=request.form['department'],
                purchase_date=date.fromisoformat(request.form['purchase_date']),
                status=request.form['status']
            )
            db.session.add(new_equipment)
            db.session.commit()
            flash('Equipment added successfully!', 'success')
            return redirect(url_for('list_equipment'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding equipment: {str(e)}', 'danger')

    return render_template('add_equipment.html')


@app.route('/equipment/<int:equipment_id>')
def equipment_detail(equipment_id):
    """View equipment details and its maintenance history."""
    equipment = Equipment.query.get_or_404(equipment_id)
    logs = MaintenanceLog.query.filter_by(equipment_id=equipment_id).order_by(
        MaintenanceLog.maintenance_date.desc()
    ).all()
    return render_template('equipment_detail.html', equipment=equipment, logs=logs)


@app.route('/equipment/<int:equipment_id>/update-status', methods=['POST'])
def update_status(equipment_id):
    """Update equipment status."""
    equipment = Equipment.query.get_or_404(equipment_id)
    new_status = request.form.get('status')
    if new_status in ['Active', 'Under Maintenance', 'Decommissioned']:
        equipment.status = new_status
        db.session.commit()
        flash(f'Status updated to {new_status}.', 'success')
    else:
        flash('Invalid status.', 'danger')
    return redirect(url_for('equipment_detail', equipment_id=equipment_id))


@app.route('/maintenance/add/<int:equipment_id>', methods=['GET', 'POST'])
def add_maintenance(equipment_id):
    """Add a maintenance log entry for a piece of equipment."""
    equipment = Equipment.query.get_or_404(equipment_id)

    if request.method == 'POST':
        try:
            new_log = MaintenanceLog(
                equipment_id=equipment_id,
                maintenance_date=date.fromisoformat(request.form['maintenance_date']),
                technician_name=request.form['technician_name'],
                issue_reported=request.form['issue_reported'],
                resolution_notes=request.form['resolution_notes'],
                next_due_date=date.fromisoformat(request.form['next_due_date'])
            )
            db.session.add(new_log)
            db.session.commit()
            flash('Maintenance log added successfully!', 'success')
            return redirect(url_for('equipment_detail', equipment_id=equipment_id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding maintenance log: {str(e)}', 'danger')

    return render_template('add_maintenance.html', equipment=equipment)


@app.route('/api/overdue')
def api_overdue():
    """Stretch goal: JSON endpoint for overdue maintenance items."""
    today = date.today()
    overdue_logs = MaintenanceLog.query.filter(MaintenanceLog.next_due_date < today).all()

    results = []
    for log in overdue_logs:
        results.append({
            'log_id': log.log_id,
            'equipment_id': log.equipment_id,
            'equipment_name': log.equipment.equipment_name,
            'serial_number': log.equipment.serial_number,
            'department': log.equipment.department,
            'maintenance_date': log.maintenance_date.isoformat(),
            'technician_name': log.technician_name,
            'issue_reported': log.issue_reported,
            'next_due_date': log.next_due_date.isoformat(),
            'days_overdue': (today - log.next_due_date).days
        })

    return jsonify({'overdue_items': results, 'count': len(results)})
