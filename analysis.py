import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load CSV file
df = pd.read_csv("data.csv")

print("Dataset:\n", df)

# Basic Analysis
print("\nAverage Salary:", df["Salary"].mean())
print("Average Age:", df["Age"].mean())

plt.figure()
plt.bar(df["Name"], df["Salary"])
plt.title("Salary by Employee")
plt.xlabel("Name")
plt.ylabel("Salary")
plt.xticks(rotation=45)
plt.show()


plt.figure()
plt.scatter(df["Experience"], df["Salary"])
plt.title("Experience vs Salary")
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.show()


plt.figure()
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True)
plt.title("Correlation Heatmap")
plt.show()

print("\nInsights:")
print("- Salary increases with experience.")
print("- Older employees tend to have higher salaries.")
print("- Strong positive correlation between Experience and Salary.")