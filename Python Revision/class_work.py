import numpy as np

marks = np.array([
    [85, 78, 90, 88],
    [75, 82, 79, 85],
    [92, 88, 95, 90],
    [65, 70, 68, 72],
    [88, 84, 86, 91]
])

student_avg = np.mean(marks, axis=1)
subject_avg = np.mean(marks, axis=0)
topper_index = np.argmax(student_avg)
class_avg = np.mean(marks)
above_avg_students = np.where(student_avg > class_avg)[0] + 1

print("Student-wise averages:", student_avg)
print("Subject-wise averages:", subject_avg)
print("Topper: Student", topper_index + 1, "with average", student_avg[topper_index])
print("Overall class average:", class_avg)
print("Students scoring above overall class average:", above_avg_students)


print ("NaN values in the array:", np.isnan(marks))


transactions = np.array([2500, 4800, 1500, 7200, 8200, 3500, 6400, 900])

high_value = transactions[transactions > 5000]
avg_transaction = np.mean(transactions)
total_high_value = np.sum(high_value)
pct_high_value = (high_value.size / transactions.size) * 100

print("Transactions above ₹5000:", high_value)
print("Average transaction amount:", avg_transaction)
print("Total value of high-value transactions:", total_high_value)
print("Percentage of transactions above ₹5000:", pct_high_value, "%")



sales = np.array([25, 30, 28, 35, 40, 32, 45, 50, 38, 42, 55, 48, 60, 52, 65])

first_5 = sales[:5]
last_5 = sales[-5:]

first_5_avg = np.mean(first_5)
last_5_avg = np.mean(last_5)

print("First 5 days sales:", first_5)
print("Last 5 days sales:", last_5)
print("First 5 days average:", first_5_avg)
print("Last 5 days average:", last_5_avg)
print("Better performing period:", "Last 5 days" if last_5_avg > first_5_avg else "First 5 days")

