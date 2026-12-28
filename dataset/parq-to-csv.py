import pandas as pd

# Load the parquet files
train = pd.read_parquet("train.parquet")

# Save as CSV
train.to_csv("gaurab_train.csv", index=False)