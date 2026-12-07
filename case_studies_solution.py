import os
import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# SETUP: Generate Dummy Excel Data
# ==========================================
def setup_dummy_excel(file_path):
    # Ensure current directory exists
    directory = os.path.dirname(file_path)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)

    # Customer Details Sheet
    customers_data = {
        'Cust ID': ['C101', 'C102', 'C103', 'C104', 'C105'],
        'Cust Name': ['Alice Smith', 'Bob Jones', 'Charlie Brown', 'David Miller', 'Emma Watson'],
        'Onboard Date': ['2022-01-05', '2022-01-15', '2022-02-01', '2022-02-20', '2022-03-10']
    }

    # Account Details Sheet
    accounts_data = {
        'Accnt ID': ['A101', 'A102', 'A103', 'A104', 'A105', 'A106'],
        'Cust ID': ['C101', 'C101', 'C102', 'C103', 'C104', 'C105'],
        'Accnt Open Date': ['2022-01-10', '2022-02-10', '2022-01-20', '2022-02-15', '2022-03-01', '2022-03-15'],
        'Accnt Type': ['Savings', 'Term Deposit', 'Savings', 'Term Deposit', 'Savings', 'Term Deposit']
    }

    # Transaction Details Sheet
    transactions_data = {
        'Accnt ID': ['A101', 'A101', 'A101', 'A102', 'A103', 'A103', 'A104', 'A105', 'A106'],
        'Tran Date': ['2022-01-12', '2022-01-25', '2022-02-05', '2022-02-10', '2022-01-22', '2022-02-18', '2022-02-15', '2022-03-05', '2022-03-15'],
        'Tran Amt': [5000, 1500, 2000, 50000, 10000, 3000, 75000, 8000, 30000],
        'Tran Type': ['Credit', 'Debit', 'Credit', 'Credit', 'Credit', 'Debit', 'Credit', 'Credit', 'Credit']
    }

    df_customers = pd.DataFrame(customers_data)
    df_accounts = pd.DataFrame(accounts_data)
    df_transactions = pd.DataFrame(transactions_data)

    with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
        df_customers.to_excel(writer, sheet_name='Customer Details', index=False)
        df_accounts.to_excel(writer, sheet_name='Account Details', index=False)
        df_transactions.to_excel(writer, sheet_name='Transaction Details', index=False)

    print(f"Dummy Excel file successfully created at: {os.path.abspath(file_path)}\n")


# ==========================================
# QUESTION 1
# ==========================================
def process_package_weights(weights):
    valid_weights = [w for w in weights if w > 0]
    processed_packages = []
    
    for weight in valid_weights:
        if weight > 20:
            surcharge = weight * 0.10
            total_weight_fee = weight + surcharge
        else:
            surcharge = 0
            total_weight_fee = weight
            
        processed_packages.append({
            'original_weight': weight,
            'surcharge': surcharge,
            'total_fee': total_weight_fee
        })
        
    return processed_packages


# ==========================================
# QUESTION 2
# ==========================================
def convert_temperature(temp, unit):
    unit = unit.strip().upper()
    if unit in ['C', 'CELSIUS']:
        converted = (temp * 9/5) + 32
        return converted, 'F'
    elif unit in ['F', 'FAHRENHEIT']:
        converted = (temp - 32) * 5/9
        return converted, 'C'
    else:
        raise ValueError("Unit must be 'C' or 'F'")


def grade_calc(assignments, midterm, final_exam):
    weighted_avg = (assignments * 0.40) + (midterm * 0.30) + (final_exam * 0.30)
    
    if weighted_avg >= 90:
        return 'A'
    elif weighted_avg >= 80:
        return 'B'
    elif weighted_avg >= 70:
        return 'C'
    elif weighted_avg >= 60:
        return 'D'
    else:
        return 'F'


# ==========================================
# QUESTION 3
# ==========================================
inventory = []

def add_book(title, author, price, quantity):
    book = {
        'title': str(title),
        'author': str(author),
        'price': float(price),
        'quantity': int(quantity)
    }
    inventory.append(book)
    return inventory


# ==========================================
# MAIN EXECUTION
# ==========================================
if __name__ == "__main__":

    # --- Question 1 Execution ---
    print("--- Question 1 Output ---")
    sample_weights = [12.5, -5, 0, 25.0, 18.2, 30.0]
    q1_results = process_package_weights(sample_weights)
    for item in q1_results:
        print(f"Weight: {item['original_weight']}kg | Surcharge: {item['surcharge']:.2f} | Total: {item['total_fee']:.2f}")
    print("\n")

    # --- Question 2 Execution ---
    print("--- Question 2 Output ---")
    temp_res, new_unit = convert_temperature(100, 'C')
    print(f"Converted Temp: 100 C -> {temp_res:.2f} °{new_unit}")
    student_grade = grade_calc(85, 92, 78)
    print(f"Final Grade: {student_grade}\n")

    # --- Question 3 Execution ---
    print("--- Question 3 Output ---")
    add_book("Python Crash Course", "Eric Matthes", 35.99, 10)
    add_book("Fluent Python", "Luciano Ramalho", 49.99, 5)
    print("Current Inventory:", inventory)
    print("\n")

    # --- Question 4 Execution ---
    print("--- Question 4 Output ---")
    
    # 1. Prepare dummy data file in current working directory
    file_path = 'Sample.xlsx'
    setup_dummy_excel(file_path)

    # 2. Load Excel Sheets
    customer_df = pd.read_excel(file_path, sheet_name='Customer Details')
    account_df = pd.read_excel(file_path, sheet_name='Account Details')
    transaction_df = pd.read_excel(file_path, sheet_name='Transaction Details')

    # Data Cleaning and Parsing
    customer_df['Onboard Date'] = pd.to_datetime(customer_df['Onboard Date'])
    account_df['Accnt Open Date'] = pd.to_datetime(account_df['Accnt Open Date'])
    transaction_df['Tran Date'] = pd.to_datetime(transaction_df['Tran Date'])

    account_df['Accnt Type'] = account_df['Accnt Type'].str.strip()
    transaction_df['Tran Type'] = transaction_df['Tran Type'].str.strip().str.upper()

    # Task 1: Accounts Opened Month-on-Month
    account_df['YearMonth'] = account_df['Accnt Open Date'].dt.to_period('M')
    mom_accounts = account_df.groupby(['YearMonth', 'Accnt Type']).size().unstack(fill_value=0)

    print("Task 1: Month-on-Month Account Summary")
    print(mom_accounts)
    
    # Plotting Task 1
    mom_accounts.plot(kind='bar', figsize=(8, 5))
    plt.title('Month-on-Month Account Openings by Type')
    plt.xlabel('Month')
    plt.ylabel('Number of Accounts Opened')
    plt.xticks(rotation=0)
    plt.legend(title='Account Type')
    plt.tight_layout()
    plt.show()

    # Task 2: Balance 1 Month After Opening (Savings)
    savings_accs = account_df[account_df['Accnt Type'].str.lower() == 'savings'].copy()
    savings_accs['Target Date'] = savings_accs['Accnt Open Date'] + pd.DateOffset(months=1)

    savings_balances = []
    for _, row in savings_accs.iterrows():
        acc_id = row['Accnt ID']
        target_dt = row['Target Date']
        
        txns = transaction_df[(transaction_df['Accnt ID'] == acc_id) & (transaction_df['Tran Date'] <= target_dt)]
        credits = txns[txns['Tran Type'] == 'CREDIT']['Tran Amt'].sum()
        debits = txns[txns['Tran Type'] == 'DEBIT']['Tran Amt'].sum()
        balance = credits - debits
        
        savings_balances.append({
            'Accnt ID': acc_id,
            'Accnt Open Date': row['Accnt Open Date'].strftime('%Y-%m-%d'),
            'Target Date': target_dt.strftime('%Y-%m-%d'),
            'Balance_1M_After': balance
        })

    print("\nTask 2: Balance 1 Month After Opening (Savings Accounts)")
    print(pd.DataFrame(savings_balances))

    # Task 3: Term Deposits Opened within 90 Days of Onboarding
    merged_acc = account_df.merge(customer_df, on='Cust ID', how='inner')
    merged_acc['Days_To_Open'] = (merged_acc['Accnt Open Date'] - merged_acc['Onboard Date']).dt.days

    term_deposits_90d = merged_acc[
        (merged_acc['Accnt Type'].str.lower() == 'term deposit') & 
        (merged_acc['Days_To_Open'] >= 0) & 
        (merged_acc['Days_To_Open'] <= 90)
    ]

    print("\nTask 3: Term Deposits Opened within 90 Days of Onboarding")
    print(term_deposits_90d[['Cust ID', 'Accnt ID', 'Onboard Date', 'Accnt Open Date', 'Days_To_Open']])

    # Task 4: Max Balance TD (Opened in 1st 90 Days) as of 1st April 2022
    target_cutoff = pd.to_datetime('2022-04-01')
    td_balances = []

    for _, row in term_deposits_90d.iterrows():
        acc_id = row['Accnt ID']
        cust_id = row['Cust ID']
        
        txns = transaction_df[(transaction_df['Accnt ID'] == acc_id) & (transaction_df['Tran Date'] <= target_cutoff)]
        credits = txns[txns['Tran Type'] == 'CREDIT']['Tran Amt'].sum()
        debits = txns[txns['Tran Type'] == 'DEBIT']['Tran Amt'].sum()
        balance = credits - debits
        
        td_balances.append({
            'Cust ID': cust_id,
            'Accnt ID': acc_id,
            'Balance_As_Of_Apr1': balance
        })

    td_balances_df = pd.DataFrame(td_balances)
    if not td_balances_df.empty:
        max_td_per_cust = td_balances_df.sort_values(['Cust ID', 'Balance_As_Of_Apr1'], ascending=[True, False])
        max_td_per_cust = max_td_per_cust.groupby('Cust ID').first().reset_index()
        print("\nTask 4: Max Balance TD per Customer as of April 1, 2022")
        print(max_td_per_cust)

