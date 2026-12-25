import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading the Dataset
df = pd.read_csv("../data/students_performance.csv")

# Create average score column
df["average_score"] = df[["math score", "reading score", "writing score"]].mean(axis=1)

# Gender-wise Average Scores
gender_scores = df.groupby("gender")[["math score", "reading score", "writing score"]].mean()
print("Average Scores by Gender:")
print(gender_scores.round(2))

# Bar Plot - Average Scores by Gender
gender_scores.plot(kind="bar", figsize=(8, 5))
plt.title("Average Scores by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.legend(title="Subject")
plt.tight_layout()
plt.savefig("../images/gender_average_scores.png")
plt.show()

# Boxplot - Score Distribution by Gender
plt.figure(figsize=(7, 5))
sns.boxplot(x="gender", y="average_score", data=df)
plt.title("Score Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Score")
plt.tight_layout()
plt.savefig("../images/gender_boxplot.png")
plt.show()