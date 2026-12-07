fee_records = {}

def record_fee(student_id, amount_paid, total_fee):
    balance = total_fee - amount_paid
    fee_records[student_id] = {"paid": amount_paid, "balance": balance}
    print(f"Fee Updated for Student ID {student_id}. Balance: {balance}")

def check_fee_status(student_id):
    return fee_records.get(student_id, "No record found")

print("<----Welcome to the School--->")