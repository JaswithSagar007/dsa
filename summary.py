from collections import deque, Counter

# Given dataset
restaurant_data = [
    {"date": "01-02-2025", "income": 6638, "highest_table": "Table 1", "tips": 62},
    {"date": "02-02-2025", "income": 12391, "highest_table": "Table 2", "tips": 39},
    {"date": "03-02-2025", "income": 12322, "highest_table": "Table 5", "tips": 18},
    {"date": "04-02-2025", "income": 12393, "highest_table": "Table 2", "tips": 73},
    {"date": "05-02-2025", "income": 10183, "highest_table": "Table 4", "tips": 83},
    {"date": "06-02-2025", "income": 14799, "highest_table": "Table 5", "tips": 81},
    {"date": "07-02-2025", "income": 6566, "highest_table": "Table 3", "tips": 92},
    {"date": "08-02-2025", "income": 11299, "highest_table": "Table 1", "tips": 85},
]

### **1️ Queue Operations (FIFO - First In, First Out)**
# Using a queue to calculate total income
daily_income_queue = deque([day['income'] for day in restaurant_data])
total_income = sum(daily_income_queue)
print(f"Total Evening Income: ₹{total_income}")

# Processing queue: Removing oldest record (first element)
daily_income_queue.popleft()
print(f"After removing the first record, remaining incomes: {list(daily_income_queue)}")

### **2️ Stack Operations (LIFO - Last In, First Out)**
# Using a stack to track highest spending tables
table_stack = []
for day in restaurant_data:
    table_stack.append(day['highest_table'])  # Push to stack

# Removing the last added table (LIFO behavior)
last_table_removed = table_stack.pop()
print(f"Last recorded highest spending table removed: {last_table_removed}")
print(f"Remaining highest spending tables in stack: {table_stack}")

### **3️ List Operations (Dynamic Data Handling)**
# Sorting popular starters
popular_starters = ["French Fries", "Garlic Bread", "Caesar Salad", "Paneer Tikka", "Bruschetta", "Spring Rolls"]
popular_starters_sorted = sorted(popular_starters)
print("Popular Starters (Sorted):", popular_starters_sorted)

# Adding a new starter to the list
popular_starters.append("Mozzarella Sticks")
print("Updated Starters List:", popular_starters)

# Removing an item from the list
popular_starters.remove("Paneer Tikka")
print("After Removing Paneer Tikka:", popular_starters)

### **4️ Additional Computations**
# Finding the table with the highest total spending
table_spending = Counter(day['highest_table'] for day in restaurant_data)
most_spending_table = max(table_spending, key=table_spending.get)
print(f"Table with Highest Spending: {most_spending_table}")

# Compute total tips collected
total_tips = sum(day['tips'] for day in restaurant_data)
print(f"Total Tips Collected: ₹{total_tips}")
