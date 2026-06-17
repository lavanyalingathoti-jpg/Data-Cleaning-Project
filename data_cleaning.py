import pandas as pd

df = pd.read_csv("raw_data.csv")

df = df.drop_duplicates()

for col in df.columns:
    if df[col].dtype == "object":
        df[col].fillna(df[col].mode()[0], inplace=True)
    else:
        df[col].fillna(df[col].mean(), inplace=True)

df.to_csv("cleaned_data.csv", index=False)

print("Data cleaned successfully!")
