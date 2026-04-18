# Expense Tracker
# Tracks expenses by name, amount, and category

import json

def load_expenses():
    """Load expenses from file if it exists."""
    try:
        with open('expenses.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_expenses(expenses):
    """Save all expenses to a JSON file."""
    with open('expenses.json', 'w') as file:
        json.dump(expenses, file, indent=2)

def save_expenses_text(expenses):
    """Save expenses summary to a text file."""
    with open('expenses_report.txt', 'w') as file:
        file.write("=" * 40 + "\n")
        file.write("        EXPENSE TRACKER REPORT\n")
        file.write("=" * 40 + "\n\n")
        
        # Total expenses
        total = sum(exp['amount'] for exp in expenses)
        file.write(f"Total Expenses: ${total:.2f}\n\n")
        
        # Category-wise spending
        categories = {}
        for exp in expenses:
            cat = exp['category']
            categories[cat] = categories.get(cat, 0) + exp['amount']
        
        file.write("Category-wise Spending:\n")
        file.write("-" * 40 + "\n")
        for cat, amount in sorted(categories.items()):
            file.write(f"{cat}: ${amount:.2f}\n")
        
        file.write("\n" + "-" * 40 + "\n")
        file.write("All Expenses:\n")
        file.write("-" * 40 + "\n")
        for exp in expenses:
            file.write(f"{exp['name']}: ${exp['amount']:.2f} ({exp['category']})\n")

def add_expense(expenses):
    """Add a new expense."""
    name = input("Enter expense name: ")
    
    try:
        amount = float(input("Enter amount: $"))
        if amount <= 0:
            print("Error: Amount must be positive")
            return expenses
    except ValueError:
        print("Error: Please enter a valid number")
        return expenses
    
    print("\nCategories:")
    print("1. Food")
    print("2. Transport")
    print("3. Shopping")
    print("4. Bills")
    print("5. Entertainment")
    print("6. Other")
    
    category_map = {
        '1': 'Food',
        '2': 'Transport',
        '3': 'Shopping',
        '4': 'Bills',
        '5': 'Entertainment',
        '6': 'Other'
    }
    
    cat_choice = input("Select category (1-6): ")
    category = category_map.get(cat_choice, 'Other')
    
    expense = {
        'name': name,
        'amount': amount,
        'category': category
    }
    
    expenses.append(expense)
    print(f"\nExpense '{name}' added successfully!")
    return expenses

def show_summary(expenses):
    """Show expense summary."""
    if not expenses:
        print("\nNo expenses recorded yet!")
        return
    
    print("\n" + "=" * 40)
    print("         EXPENSE SUMMARY")
    print("=" * 40)
    
    # Total
    total = sum(exp['amount'] for exp in expenses)
    print(f"\nTotal Expenses: ${total:.2f}")
    
    # Category-wise
    print("\nCategory-wise Spending:")
    print("-" * 40)
    
    categories = {}
    for exp in expenses:
        cat = exp['category']
        categories[cat] = categories.get(cat, 0) + exp['amount']
    
    for cat, amount in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        percentage = (amount / total) * 100
        print(f"{cat:15} ${amount:8.2f} ({percentage:5.1f}%)")
    
    # All expenses
    print("\n" + "-" * 40)
    print("All Expenses:")
    print("-" * 40)
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. {exp['name']:15} ${exp['amount']:8.2f} ({exp['category']})")
    
    print("=" * 40)

def main():
    print("=" * 40)
    print("       EXPENSE TRACKER")
    print("=" * 40)
    
    expenses = load_expenses()
    print(f"\nLoaded {len(expenses)} existing expenses.")
    
    while True:
        print("\n--- MENU ---")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Save & Exit")
        
        choice = input("\nEnter choice (1-3): ")
        
        if choice == '1':
            expenses = add_expense(expenses)
        elif choice == '2':
            show_summary(expenses)
        elif choice == '3':
            if expenses:
                save_expenses(expenses)
                save_expenses_text(expenses)
                print("\nExpenses saved to 'expenses.json'")
                print("Report saved to 'expenses_report.txt'")
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
    