def inspect_column(df, *cols):
    for col in cols:
        print("\nFirst 5 Values:")
        print(df[col].head(5).to_list())
        print("\nLast 5 Values:")
        print(df[col].tail(5).to_list())
        print(f"\nColumn Name: {col}")
        print(f"Data Type: {df[col].dtype}")
        print(f"Unique Values: {df[col].unique()}")
        print(f"Missing Values: {df[col].isna().sum()}")
        print("-" * 50)