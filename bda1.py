import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load the dataset
# Using seaborn's built-in loader for convenience
df = sns.load_dataset('iris')

# --- Feature Information ---
print("--- Feature Information ---")
print(f"Number of features: {df.shape[1]}")

print("\nFeature Types:")
print(df.dtypes)

# --- Summary Statistics ---
print("\n--- Summary Statistics ---")

# describe() provides count, mean, std, min, max, and percentiles
summary = df.describe().T

# Calculate range
summary['range'] = summary['max'] - summary['min']

# Calculate variance
summary['variance'] = df.select_dtypes(include=['number']).var()

# Print selected statistics
print(summary[['min', 'max', 'mean', 'range', 'std', 'variance', '25%', '50%', '75%']])

# --- Data Visualization: Histograms ---

# Creating a grid of histograms for numeric features
df.hist(edgecolor='black', linewidth=1.2, figsize=(12, 8))

plt.suptitle("Feature Distributions (Histograms)")
plt.show()

# --- Data Visualization: Combined Boxplot ---

plt.figure(figsize=(10, 6))

sns.boxplot(data=df)

plt.title("Comparison of Feature Distributions and Outliers")

plt.ylabel("Measurement (cm)")

plt.show()