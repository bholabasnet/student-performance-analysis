import pandas as pd
import matplotlib.pyplot as plt

# Loading the Dataset
df = pd.read_csv("../data/students_performance.csv")

# Lunch Type Analysis
lunch_scores = df.groupby("lunch")[["math score", "reading score", "writing score"]]
print("Average Scores by Lunch Type:")
print(lunch_scores.mean().round(2))

# Visualization
lunch_scores.mean().plot(kind="bar", figsize=(8, 5))
plt.title("Average Scores by Lunch Type")
plt.xlabel("Lunch Type")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.legend(title="Subject")
plt.tight_layout()
plt.savefig("../images/lunch_vs_average_scores.png")
plt.show()