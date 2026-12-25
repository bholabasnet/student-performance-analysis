import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading the Dataset
df = pd.read_csv("../data/students_performance.csv")

# Correlation Matrix
corr = df[["math score", "reading score", "writing score"]].corr()
print("Correlation Matrix:")
print(corr.round(3))

# Heatmap
plt.figure(figsize=(7, 5))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Correlation Between Scores")
plt.tight_layout()
plt.savefig("../images/score_correlation_matrix.png")
plt.show()