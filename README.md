Personal Finance & Expense Tracker

A web-based personal finance tracker built with Django to record daily expenses, track income sources, and manage monthly budgets.<br>
Live Demo: pythonanywhere.com <br>

Features

• User Authentication: Register, log in, and log out securely with user-isolated financial records. <br>
• Expense & Income Tracking: Add daily expenses with categories (Food, Transport, College, Bills, Other), payment methods (Cash, eSewa, Khalti, Mobile Banking), and notes.<br>
• Monthly Budget Monitor: Set a monthly spending limit with a visual progress bar and overspending alert.<br>
• Category Breakdown & Filtering: Filter expenses by category and view total spending grouped by category.<br>
• CRUD & CSV Export: Edit or delete existing expense entries and export transaction history as a CSV file.<br>

Tech Stack

• Backend: Python, Django <br>
• Frontend: HTML, Bootstrap 5 (django-bootstrap5)<br>
• Database: SQLite<br>
• Deployment: PythonAnywhere<br>

Local Setup

1. Clone the repository:bash <br>
git clone https://github.com/jayp7-ui/Expense-Tracker.git <br>
cd Expense-Tracker <br>
Use code with caution.<br>

2. Create and activate a virtual environment:bash <br>
python -m venv venv <br>
venv\Scripts\activate <br>
Use code with caution. <br>

3. Install dependencies:bash <br>
pip install -r requirements.txt <br>
Use code with caution. <br>

4. Apply database migrations and start the server:bash <br>
python manage.py migrate <br>
python manage.py runserver <br>
Use code with caution. <br>

5. Open http://127.0.0 in your browser.