import pandas as pd
import matplotlib.pyplot as plt

# Loading the Dataset
df = pd.read_csv("../data/students_performance.csv")

# Test Preparation Impact
prep_group = df.groupby("test preparation course")[["math score", "reading score", "writing score"]]
print("Average Scores by Test Preparation:")
print(prep_group.mean().round(2))

# Visualization
prep_group.mean().plot(kind="bar", figsize=(8, 5))
plt.title("Average Scores by Test Preparation")
plt.xlabel("Test Preparation Course")
plt.ylabel("Average Score")
plt.xticks(rotation=0)
plt.legend(title="Subject")
plt.tight_layout()
plt.savefig("../images/test_prep_impact.png")
plt.show()