def remove_outliers(df,col):
    df[col] = df[col].dropna()
    q1=df[col].quantile(0.25)
    q3=df[col].quantile(0.75)
    iqr = q3 - q1
    lower_limit = q1 - (1.5 * iqr)
    upper_limit = q3 + (1.5 * iqr)
    cleaned_df = df.loc[
        (df[col] >= lower_limit) &
        (df[col] <= upper_limit)
        ].copy()
    print("Original rows:", len(df))
    print("Cleaned rows:", len(cleaned_df))
    print("Removed rows:", len(df) - len(cleaned_df))

    return cleaned_df
