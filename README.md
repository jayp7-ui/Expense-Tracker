Personal Finance & Expense Tracker

A web-based personal finance tracker built with Django to record daily expenses, track income sources, and manage monthly budgets.
Live Demo: pythonanywhere.com

Features

• User Authentication: Register, log in, and log out securely with user-isolated financial records.
• Expense & Income Tracking: Add daily expenses with categories (Food, Transport, College, Bills, Other), payment methods (Cash, eSewa, Khalti, Mobile Banking), and notes.
• Monthly Budget Monitor: Set a monthly spending limit with a visual progress bar and overspending alert.
• Category Breakdown & Filtering: Filter expenses by category and view total spending grouped by category.
• CRUD & CSV Export: Edit or delete existing expense entries and export transaction history as a CSV file.

Tech Stack

• Backend: Python, Django
• Frontend: HTML, Bootstrap 5 (django-bootstrap5)
• Database: SQLite
• Deployment: PythonAnywhere

Local Setup

1. Clone the repository:bash
git clone https://github.com/jayp7-ui/Expense-Tracker.git
cd Expense-Tracker
Use code with caution.

2. Create and activate a virtual environment:bash
python -m venv venv
venv\Scripts\activate
Use code with caution.

3. Install dependencies:bash
pip install -r requirements.txt
Use code with caution.

4. Apply database migrations and start the server:bash
python manage.py migrate
python manage.py runserver
Use code with caution.

5. Open http://127.0.0 in your browser.