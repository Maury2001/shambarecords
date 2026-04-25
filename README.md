SmartSeason Field Monitoring System

A Django-based web application for tracking crop progress across multiple fields during a growing season. This system enables administrators to manage field agents and monitor field updates, while field agents can update field progress and add observations.

🚀 Features
=>User Management
Admin creates and manages users (Field Agents)
Uses Django’s built-in authentication system
No custom roles implemented:
Admin → Django Admin Dashboard
Field Agents → Regular authenticated users with is_active=True

🌾 Field Management
Create and manage fields
Assign fields to field agents
Each field contains:
Name
Crop type
Planting date
Current stage


📝 Field Updates

Field agents can:

Update the stage of a field
Add notes/observations

Admins can:

View all fields
Monitor updates across all agents
Field Stages

Fields follow a simple lifecycle:

Planted
Growing
Ready
Harvested
📊 Field Status Logic

Each field has a computed status:

Active
At Risk
Completed
🧠 Logic Used

The status is determined based on:

Current stage
Planting date
Time elapsed since planting
✅ Completed
Field stage is Harvested
⚠️ At Risk
Field has been in an early stage (Planted or Growing) longer than expected:
🌱 Active
Field is progressing normally and does not meet “At Risk” or “Completed” conditions

This logic is intentionally simple and can be improved with real agricultural data (e.g., crop-specific growth timelines, weather conditions, etc.)

📈 Dashboard
Admin Dashboard
Overview of all fields
Total number of fields
Status breakdown (Active, At Risk, Completed)
Field Agent Dashboard
View assigned fields only
Track progress and updates

🛠️ Tech Stack
Backend: Django
Database: SQLite (default, can be changed to PostgreSQL)
Frontend: Django Templates
Authentication: Django built-in auth system


⚙️ Setup Instructions
1. Clone the repository
git clone https://github.com/your-username/smartseason.git
cd smartseason
2. Create a virtual environment
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
3. Install dependencies
pip install django
4. Run migrations
python manage.py migrate
5. Create superuser (Admin)
python manage.py createsuperuser
6. Run the server
python manage.py runserver
7. Access the app
Admin panel: http://127.0.0.1:8000/admin/
Application: http://127.0.0.1:8000/
🔑 Demo Credentials (Example)
Admin:
username: admin
password: admin123

Field Agent:
username: agent1
password: agent123


🧩 Design Decisions
Used Django’s built-in authentication instead of custom roles to reduce complexity
Leveraged Django Admin for fast and reliable admin interface
Kept the system simple and focused on core functionality as per requirements
Status logic is rule-based and easy to extend
⚠️ Assumptions
Admin is responsible for creating and assigning field agents
Field agents only interact with assigned fields
Status logic is simplified due to lack of real-world agricultural data
No external APIs were included

🔮 Possible Improvements
Role-based permissions (e.g., Django Groups)
Crop-specific growth timelines
Notifications for “At Risk” fields
REST API (Django REST Framework)
Modern frontend (React / Next.js)
Deployment (AWS, Heroku, etc)
