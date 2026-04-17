import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = sns.load_dataset('tips')
print(df.head())
# Histogram
plt.figure()
sns.histplot(df['total_bill'], kde=True)
plt.title("Histogram of Total Bill")
plt.savefig("histogram.png")
plt.show()

# Boxplot
plt.figure()
sns.boxplot(x=df['total_bill'])
plt.title("Boxplot of Total Bill")
plt.savefig("boxplot.png")
plt.show()

# Group comparison
plt.figure()
sns.boxplot(x='sex', y='total_bill', data=df)
plt.title("Total Bill by Gender")
plt.savefig("group_comparison.png")
plt.show()