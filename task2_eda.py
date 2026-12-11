import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def perform_eda(csv_file_path):
  # Load Dataset
  df = pd.read_csv(csv_file_path)

  print("--- Dataset Info ---")
  print(df.info())
  print("\n--- Summary Statistics ---")
  print(df.describe())
  print("\n--- Missing Values ---")
  print(df.isnull().sum())

  # Visualizing Distributions and Trends
  plt.figure(figsize=(10, 5))
  numeric_cols = df.select_dtypes(include=[np.number]).columns

  if len(numeric_cols) > 0:
    # Correlation Heatmap
    sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("eda_correlation_heatmap.png")
    plt.show()

  return df


# Execute EDA on the generated dataset
if __name__ == "__main__":
  perform_eda("scraped_products.csv")
