import matplotlib.pyplot as plt
import pandas as pd

# Load your existing employees.csv
df = pd.read_csv("employees.csv")

# 1. Bar Chart: Average salary per department with values on the bars
avg_salary = df.groupby("department")["salary"].mean()

bars = plt.bar(avg_salary.index, avg_salary.values)
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, yval + 1000, f"{yval:.0f}", ha="center")

plt.savefig("bar_avg_salary.png")
plt.show()

# 2. Histogram: Salary distribution with 5 bins
plt.hist(df["salary"], bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.savefig("hist_salary.png")
plt.show()

# 3. Scatter Plot: ID vs Salary coloured by department with a legend
for dept, group in df.groupby("department"):
    plt.scatter(group["id"], group["salary"], label=dept)

plt.title("Employee ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.grid(True)
plt.savefig("scatter_id_salary.png")
plt.show()

# 4. Line Chart: Monthly sales (Jan to Jun) with markers
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.plot(months, sales, marker="o", label="Sales")
plt.title("Monthly Sales (Jan to Jun)")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.savefig("line_monthly_sales.png")
plt.show()