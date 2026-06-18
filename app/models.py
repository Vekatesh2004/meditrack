from app.database import db
from datetime import date


class Equipment(db.Model):
    __tablename__ = 'equipment'

    equipment_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    equipment_name = db.Column(db.String(100), nullable=False)
    serial_number = db.Column(db.String(50), unique=True, nullable=False)
    department = db.Column(db.String(100), nullable=False)
    purchase_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), nullable=False, default='Active')

    # Relationship: one equipment -> many maintenance logs
    maintenance_logs = db.relationship('MaintenanceLog', backref='equipment', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Equipment {self.equipment_name} ({self.serial_number})>'


class MaintenanceLog(db.Model):
    __tablename__ = 'maintenance_log'

    log_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey('equipment.equipment_id'), nullable=False)
    maintenance_date = db.Column(db.Date, nullable=False)
    technician_name = db.Column(db.String(100), nullable=False)
    issue_reported = db.Column(db.Text, nullable=False)
    resolution_notes = db.Column(db.Text, nullable=False)
    next_due_date = db.Column(db.Date, nullable=False)

    def __repr__(self):
        return f'<MaintenanceLog {self.log_id} for Equipment {self.equipment_id}>'

    @property
    def is_overdue(self):
        return self.next_due_date < date.today()
