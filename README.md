🏠 Property Rent Management System

A complete digital solution to manage rental properties, tenants, monthly rent collection, electricity billing, maintenance, and communication between property owners and tenants.
This system simplifies record keeping, automates reminders, and keeps all rental activities organized in one platform.


📌 Features
👤 Tenant Management

Add and update tenant information
Track tenant move-in and move-out dates
Upload tenant documents (agreement, ID proof, etc.)

💰 Rent Management

Create property units and assign tenants
Generate monthly rent invoices automatically
Track paid, pending, and overdue rent
Send payment reminders

⚡ Utility (Electricity/Water) Billing

Record meter readings monthly
Auto-calculate bill based on unit rate
Add extra charges or discounts if needed

🛠 Maintenance Tracking

Add maintenance requests from landlord or tenant
Track pending and completed maintenance tasks
Assign estimated and actual cost

📒 Expense & Income Tracking

Record all property-related expenses
Store receipts digitally
View monthly/yearly financial reports

📲 Notifications & Reports

Automated reminders for rent due, maintenance, and meter readings
Export reports in PDF or Excel (Rent, Bill, Tenant Summary, etc.)



🏗️ Tech Stack (Modify as Needed)
Layer	Technology
Backend	Django / Django REST Framework
Frontend	Django//HTML/CSS/JS/JINJA
Database	PostgreSQL / MySQL / SQLite
Storage	AWS S3 / Local Media
Authentication	JWT / Django auth


🚀 Installation
git clone https://github.com/yourusername/property-rent-manager.git
cd property-rent-manager
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

📂 Project Structure
property-rent-manager/
│
├── backend/
│   ├── models/ (Tenant, Rent, Electricity, Maintenance…)
│   ├── views/
│   ├── serializers/
│   └── settings.py
│
├── frontend/
│   ├── src/
│   ├── components/
│   └── screens/
│
└── README.md


📝 How It Works

Add Properties & Units
Create property records, add rooms/flats, and set default rent, electricity rate, and deposit.

Add Tenant
Assign a tenant to a property unit and store rental agreement terms.

Monthly Rent Generation
System generates rent invoices automatically at the beginning of each month.

Enter Electricity Reading
Owner/admin enters meter reading → bill auto-calculates.

Payment & Reporting
Tenant pays online/offline → update system → financial summary updates.

Maintenance & Communication
Tenants can request repairs, owners can update status and costs.


👨‍💻 Author

Your Name
📧 Email: rohansinghoo62@gmail.com
🌐 Portfolio: -
