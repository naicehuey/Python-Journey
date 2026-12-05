class Expense:
    def __init__(self, category, amount, description, date):
        self.category = category
        self.amount = amount
        self.description = description
        self.date = date

    def __str__(self):
        return f"""
            category: {self.category}
            Description: {self.description}
            Amount: {self.Amount}
            Date: {self.date}
        """

    def diplay(self):
        print(f"""
            Category: {self.category}
            Amount: {self.amount}
            Description: {self.description}
            Date: {self.date}
        """)

class Budget:
    def __init__(self, category, limit, spending):
        self.category = category
        self.limit = limit
        self.spending = []

    def display(self):
        print(f"""
            Category: {self.category}
            Limit: {self.limit}
            Spending:
                {"\n".join(str(expense) for expense in self.spending)}
        """)

    def adding_expense(self, expense):
        self.spending.append(expense)

    def removing_expense(self, expense):
        self.spending.remove(expense)

    def count_expense(self):
        return len(self.spending)

    def member_limit(self):
        return 5000

class FamilyBudget(Budget):

    def member_limit(self):
        return 10000

class FriendlyBudget(Budget):

    def member_limit(self):
        return 7000

class FinanceManager:
    def __init__(self):
        self.expenses = []
        self.budget = []

    def add_expense(self, expense):
        limit_message = self.check_limit()

        if limit_message:
            return limit_message

        self.expenses.append(expense)
        return "Successfully added."

    def remove_expense(self, category):
        expense = self.search(category)

        if not expense():
            return "Don't have expense entry or it has already been removed."
        
        self.expenses.remove(expense)
        return "Expense removed successfully."

    def search(self, category):
        for expense in self.expenses:
            if expense.category == category:
                return expense

        return None

    def calculate_totals(self):
        for expense in self.expenses:
            expense.amount += expense.amount
            return expense.amount

        return None


    def check_budget(self, budget):
        for item in self.budgets:
            if item.categery == budget:
                return budget

        return None

    def check_limit(self, budget):
        amount = 0

        for expense in self.expenses:
            amount += expense.amount
            if amount > budget.member_limit():
                return "You have reached your limit."

        return None

    def source_expense_report(self):
        count = 0
        amount = 0

        for expense in self.expenses:
            count += 1
            amount += expense.amount

        return count, amount

    def source_budget_report(self):
        normalbudget = 0
        familybudget = 0
        friendlybudget = 0

        for budget in self.budgets:
            if budget == Budget.budget:
                normalbudget += 1

            elif budget == FamilyBudget.budget:
                familybudget += 1

            elif budget == FriendlyBudget.budget:
                friendlybudget += 1

        return normalbudget, familybudget, friendlybudget

    def report(self):
        Expense.diplay()

        self.source_expense_report()

        self.source_budget_report()


budget1 = Budget("Food")