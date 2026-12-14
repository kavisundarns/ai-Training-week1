import pandas as pd
import matplotlib.pyplot as plt

# Load employee dataset
df = pd.read_csv("employees.csv")

# Normalize column names
df.columns = df.columns.str.strip().str.lower()

# =====================================
# 1. BAR CHART
# Average Salary per Department
# =====================================

avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

bars = plt.bar(
    avg_salary.index,
    avg_salary.values,
    color="skyblue",
    edgecolor="black"
)

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

# Display values on bars
plt.bar_label(bars, fmt="%.2f", padding=3)
plt.margins(y=0.15)

plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()
plt.close()


# =====================================
# 2. HISTOGRAM
# Salary Distribution with 5 Bins
# =====================================

plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"].dropna(),
    bins=5,
    color="orange",
    edgecolor="black"
)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()
plt.close()


# =====================================
# 3. SCATTER PLOT
# Employee ID vs Salary by Department
# =====================================

plt.figure(figsize=(8, 5))

for department, group in df.groupby("department"):

    plt.scatter(
        group["id"],
        group["salary"],
        label=department,
        s=70
    )

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("scatter_plot.png", dpi=300)
plt.show()
plt.close()


# =====================================
# 4. LINE CHART
# Monthly Sales from January to June
# =====================================

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(
    months,
    sales,
    marker="o",
    color="green",
    linewidth=2,
    label="Monthly Sales"
)

plt.title("Monthly Sales - January to June")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("line_chart.png", dpi=300)
plt.show()
plt.close()

print("All four charts saved successfully!")