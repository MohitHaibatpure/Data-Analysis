import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
data = pd.read_csv("student_data.csv")

print("----- First 5 Records -----")
print(data.head())

print("\n----- Dataset Info -----")
print(data.info())

print("\n----- Statistical Summary -----")
print(data.describe())

# Calculate average of Math column
avg_math = data["Math"].mean()
print("\nAverage Math Marks:", avg_math)

# Average of all subjects
subject_avg = data[["Math", "Science", "English"]].mean()
print("\nAverage Marks of Subjects:\n", subject_avg)

# ---------------- Bar Chart ----------------
subject_avg.plot(kind="bar")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.show()

# ---------------- Scatter Plot ----------------
plt.scatter(data["Hours_Studied"], data["Math"])
plt.title("Study Hours vs Math Marks")
plt.xlabel("Hours Studied")
plt.ylabel("Math Marks")
plt.show()

# ---------------- Heatmap (Correlation) ----------------
correlation = data.corr(numeric_only=True)

plt.imshow(correlation, cmap="coolwarm", interpolation="nearest")
plt.colorbar()

plt.xticks(range(len(correlation.columns)), correlation.columns, rotation=45)
plt.yticks(range(len(correlation.columns)), correlation.columns)

plt.title("Correlation Heatmap")
plt.show()