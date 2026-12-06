import pandas as pd
import numpy as np

def clean_data(df):

    # 1. Preserve original dataset
    df = df.copy()

    # 2. Standardise column names
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(' ', '_')
        .str.replace(r'[^a-zA-Z0-9_]', '', regex=True)
    )

    # 3. Remove unnamed columns
    df = df.loc[:, ~df.columns.str.contains('^unnamed', case=False)]

    # 4. Replace empty strings with NaN
    df.replace(r'^\s*$', np.nan, regex=True, inplace=True)

    # 5. Remove duplicate records
    df.drop_duplicates(inplace=True)

    # 6. Standardise text columns
    text_cols = df.select_dtypes(include='object').columns

    for col in text_cols:
        df[col] = (
            df[col]
            .str.strip()
            .str.replace(r'\s+', ' ', regex=True)
            .str.title()
        )

    # 7. Convert date columns into datetime
    date_cols = [col for col in df.columns if 'date' in col]

    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')

    # 8. Standardise IsLive column
    if 'islive' in df.columns:
        df['islive'] = df['islive'].replace({
            'Y': 'Yes',
            'N': 'No'
        })

    # 9. Identify constant columns
    constant_cols = [
        col for col in df.columns
        if df[col].nunique(dropna=False) <= 1
    ]

    # 10. Check missing values
    missing_summary = pd.DataFrame({
        'Missing_Count': df.isnull().sum(),
        'Missing_Percentage': (df.isnull().mean() * 100).round(2)
    })

    # 11. Return cleaned dataset and quality reports
    return df, missing_summary, constant_cols