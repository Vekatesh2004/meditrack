# MediTrack — Hospital Equipment & Inventory Management System

A Flask-based web application for tracking medical equipment and maintenance history in a hospital setting.

## Features
- Add and manage medical equipment inventory
- Track maintenance history per equipment
- Filter equipment by department or status
- Dashboard with summary stats and overdue maintenance alerts
- JSON API endpoint for overdue maintenance items

## Tech Stack
- Python Flask
- MySQL (Amazon RDS)
- Gunicorn + Nginx
- Bootstrap 5 (UI)

## Local Development

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables (copy .env.example to .env and edit)
cp .env.example .env

# Run development server
python run.py
```

## Deployment
See the `deployment/` folder for systemd and Nginx configuration files.
