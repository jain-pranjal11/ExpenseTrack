import os

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, abort
)

from database import get_db_connection, create_table
from datetime import date
import math

app = Flask(__name__)

# app.secret_key = "expense-track-development-key"
app.secret_key = os.environ.get(
    "SECRET_KEY",
    "expense-track-development-key"
)

create_table()

# Categories available in our application
CATEGORIES = [
    "Food", "Travel", "Shopping",
    "Bills", "Salary", "Other"
]


# Validate transaction information
def validate_transaction(form):

    title = form.get("title", "").strip()
    amount_input = form.get("amount", "").strip()
    category = form.get("category", "")
    transaction_type = form.get("type", "")
    transaction_date = form.get("date", "")
    description = form.get("description", "").strip()

    if not all([
        title, amount_input, category,
        transaction_type, transaction_date
    ]):
        return None, "Please fill all required fields."

    try:
        amount = float(amount_input)

        if not math.isfinite(amount) or amount <= 0:
            raise ValueError

    except ValueError:
        return None, "Please enter a valid positive amount."

    if category not in CATEGORIES:
        return None, "Invalid category."

    if transaction_type not in ["Income", "Expense"]:
        return None, "Invalid transaction type."

    try:
        date.fromisoformat(transaction_date)
    except ValueError:
        return None, "Please enter a valid date."

    data = (
        title,
        amount,
        category,
        transaction_type,
        transaction_date,
        description
    )

    return data, None


# Home route
@app.route("/")
def home():
    return redirect(url_for("transactions"))


# Add transaction
@app.route("/add", methods=["GET", "POST"])
def add_transaction():

    if request.method == "POST":

        data, error = validate_transaction(request.form)

        if error:
            flash(error, "error")
            return redirect(url_for("add_transaction"))

        conn = get_db_connection()

        conn.execute("""
            INSERT INTO transactions
            (title, amount, category, type, date, description)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, data)

        conn.commit()
        conn.close()

        flash("Transaction added successfully!", "success")

        return redirect(url_for("transactions"))

    return render_template(
        "add_transaction.html",
        today=date.today().isoformat()
    )


# View and filter transactions
@app.route("/transactions")
def transactions():

    selected_type = request.args.get("type", "")
    selected_category = request.args.get("category", "")

    query = "SELECT * FROM transactions WHERE 1=1"
    params = []

    if selected_type in ["Income", "Expense"]:
        query += " AND type = %s"
        params.append(selected_type)
    else:
        selected_type = ""

    if selected_category in CATEGORIES:
        query += " AND category = %s"
        params.append(selected_category)
    else:
        selected_category = ""

    query += " ORDER BY date DESC, id DESC"

    conn = get_db_connection()

    records = conn.execute(
        query, params
    ).fetchall()

    conn.close()

    return render_template(
        "transactions.html",
        records=records,
        categories=CATEGORIES,
        selected_type=selected_type,
        selected_category=selected_category
    )


# Edit transaction
@app.route("/edit/<int:transaction_id>", methods=["GET", "POST"])
def edit_transaction(transaction_id):

    conn = get_db_connection()

    transaction = conn.execute(
        "SELECT * FROM transactions WHERE id = %s",
        (transaction_id,)
    ).fetchone()

    conn.close()

    if transaction is None:
        abort(404)

    if request.method == "POST":

        data, error = validate_transaction(request.form)

        if error:
            flash(error, "error")
            return redirect(
                url_for(
                    "edit_transaction",
                    transaction_id=transaction_id
                )
            )

        conn = get_db_connection()

        conn.execute("""
            UPDATE transactions
            SET title = %s,
                amount = %s,
                category = %s,
                type = %s,
                date = %s,
                description = %s
            WHERE id = %s
        """, data + (transaction_id,))

        conn.commit()
        conn.close()

        flash("Transaction updated successfully!", "success")

        return redirect(url_for("transactions"))

    return render_template(
        "edit_transaction.html",
        transaction=transaction,
        categories=CATEGORIES
    )


# Delete transaction
@app.route("/delete/<int:transaction_id>", methods=["POST"])
def delete_transaction(transaction_id):

    conn = get_db_connection()

    cursor = conn.execute(
        "DELETE FROM transactions WHERE id = %s",
        (transaction_id,)
    )

    conn.commit()
    deleted = cursor.rowcount

    conn.close()

    if deleted:
        flash("Transaction deleted successfully!", "success")
    else:
        flash("Transaction not found.", "error")

    return redirect(url_for("transactions"))

# Dashboard
@app.route("/dashboard")
def dashboard():

    conn = get_db_connection()

    # 1. Calculate total income
    total_income = conn.execute("""
    SELECT COALESCE(SUM(amount), 0) AS total_income
    FROM transactions
    WHERE type = 'Income'
    """).fetchone()["total_income"]

    # 2. Calculate total expenses
    total_expenses = conn.execute("""
    SELECT COALESCE(SUM(amount), 0) AS total_expenses
    FROM transactions
    WHERE type = 'Expense'
    """).fetchone()["total_expenses"]

    # 3. Calculate remaining balance
    balance = total_income - total_expenses

    # 4. Count all transactions
    total_transactions = conn.execute("""
    SELECT COUNT(*) AS total_transactions
    FROM transactions
    """).fetchone()["total_transactions"]

    # 5. Monthly income and expense summary
    monthly_summary = conn.execute("""
    SELECT
        TO_CHAR(TO_DATE(date, 'YYYY-MM-DD'), 'YYYY-MM') AS month,
        SUM(CASE WHEN type = 'Income' THEN amount ELSE 0 END) AS income,
        SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS expenses
    FROM transactions
    GROUP BY TO_CHAR(TO_DATE(date, 'YYYY-MM-DD'), 'YYYY-MM')
    ORDER BY month DESC
    LIMIT 6
    """).fetchall()
    
    # 6. Category-wise expense summary
    category_summary = conn.execute("""
        SELECT
            category,
            SUM(amount) AS total
        FROM transactions
        WHERE type = 'Expense'
        GROUP BY category
        ORDER BY total DESC
    """).fetchall()

    # Prepare monthly data for charts
    monthly_labels = [
    item["month"] for item in reversed(monthly_summary)
    ]

    monthly_income = [
    item["income"] for item in reversed(monthly_summary)
    ]

    monthly_expenses = [
    item["expenses"] for item in reversed(monthly_summary)
    ]

    # Prepare category data for charts
    category_labels = [
    item["category"] for item in category_summary
    ]

    category_totals = [
    item["total"] for item in category_summary
    ]
    conn.close()

    return render_template(
        "dashboard.html",
        total_income=total_income,
        total_expenses=total_expenses,
        balance=balance,
        total_transactions=total_transactions,
        monthly_summary=monthly_summary,
        category_summary=category_summary,
        monthly_labels=monthly_labels,
        monthly_income=monthly_income,
        monthly_expenses=monthly_expenses,
        category_labels=category_labels,
        category_totals=category_totals
    )

if __name__ == "__main__":
    app.run(debug=False)
