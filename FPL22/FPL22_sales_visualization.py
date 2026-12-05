
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for _ in range(n):
    label, sales = input().split()
    records.append([label, float(sales)])

df = pd.DataFrame(records, columns=["Label", "Sales"])

# Total sales
total_sales = df["Sales"].sum()

# Highest sales (idxmax selects the first occurrence)
max_index = df["Sales"].idxmax()
highest_label = df.loc[max_index, "Label"]
highest_value = df.loc[max_index, "Sales"]

# Matplotlib Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(x=list(range(n)), y=df["Sales"])
plt.xticks(range(n), df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

print("Total Sales: {:.2f}".format(total_sales))
print("Highest Sales: {} ({:.2f})".format(
    highest_label, highest_value
))
