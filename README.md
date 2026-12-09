# ExpenseTrack – Personal Expense Management System

ExpenseTrack is a web-based personal finance management application built using Python, Flask, and SQLite. It helps users record income and expenses, manage financial transactions, and monitor their financial activities through an interactive dashboard.

## Features

- **Dashboard:** View total income, total expenses, remaining balance, and transaction count.
- **Transaction Management:** Add, view, edit, and delete financial transactions.
- **Transaction Filtering:** Filter transactions by type (Income or Expense) and category.
- **Monthly Financial Overview:** Visualize monthly income and expenses using interactive bar charts.
- **Category-wise Expense Analysis:** Understand spending distribution across different categories using doughnut charts.
- **Monthly Summary:** View monthly income and expense records.
- **Responsive UI:** User-friendly interface designed for desktop and mobile screens.
- **Input Validation:** Validate transaction details before saving them.

## Technology Stack

| Technology | Purpose                       |
|------------|-------------------------------|
| Python     | Backend programming           |
| Flask      | Web application framework     |
| SQLite     | Database management           |
| HTML5      | Web page structure            |
| CSS3       | Styling and responsive design |
| JavaScript | Client-side functionality     |
| Chart.js   | Interactive financial charts  |
| Jinja2     | Dynamic HTML templating       |

## Project Structure

```text
ExpenseTrack/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   └── .gitkeep
│
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── transactions.html
    ├── add_transaction.html
    └── edit_transaction.html
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jain-pranjal11/ExpenseTrack.git
```

### 2. Navigate to the project directory

```bash
cd ExpenseTrack
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

```text
http://127.0.0.1:5000
```

The SQLite database and required table are initialized by the application.

## Transaction Categories

The application supports the following categories:

- Food
- Travel
- Shopping
- Bills
- Salary
- Other

## Database

ExpenseTrack uses SQLite to store transaction records.

Each transaction contains:

- Transaction ID
- Title
- Amount
- Category
- Transaction Type
- Date
- Description

## Future Improvements

- User authentication and registration.
- Date-range filtering.
- Export transactions to CSV or Excel.
- Monthly budget management.
- Downloadable financial reports.
- Advanced financial analytics.

## Author

**Pranjal Jain**

B.Tech – Computer Science and Engineering

GitHub: [jain-pranjal11](https://github.com/jain-pranjal11)

---

*ExpenseTrack – Track your money, understand your spending, and manage your finances better.*
## Live Demo

Visit ExpenseTrack: https://expensetrack-qmhp.onrender.com/