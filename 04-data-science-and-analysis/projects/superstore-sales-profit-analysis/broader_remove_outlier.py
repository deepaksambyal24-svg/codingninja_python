import numpy as np
import pandas as pd


def remove_outliers_2(df, columns, rare_threshold=0.01):

    cleaned_df = df.copy()

    # Validate column input
    if isinstance(columns, str):
        columns = [columns]

    if not columns:
        raise ValueError("Please provide at least one column.")

    invalid_columns = set(columns) - set(df.columns)

    if invalid_columns:
        raise ValueError(f"Columns not found: {invalid_columns}")

    # Accept only Y or N
    def get_yes_no(message):

        while True:
            choice = input(message).strip().lower()

            if choice in ('y', 'n'):
                return choice

            print("Invalid input! Enter only Y or N.")

    # Display report
    def display_report(column, flagged, total):

        print("\n========== OUTLIER REPORT ==========")
        print("Column:", column)
        print("Flagged Records:", flagged)
        print("Percentage:", round(flagged / total * 100, 2), "%")

    # Process each column
    for column in columns:

        print(f"\n\n{'=' * 60}")
        print("PROCESSING COLUMN:", column)
        print("=" * 60)

        series = cleaned_df[column]

        # Identify numerical columns
        if pd.api.types.is_numeric_dtype(series):

            # Validate numerical data
            valid_values = series.dropna()

            if not np.isfinite(valid_values).all():
                print("Infinite values detected. Skipping column.")
                continue

            # IQR calculation using 3 * IQR
            q1 = series.quantile(0.25)
            q3 = series.quantile(0.75)

            iqr = q3 - q1

            lower_limit = q1 - (3 * iqr)
            upper_limit = q3 + (3 * iqr)

            outlier_mask = (
                (series < lower_limit) |
                (series > upper_limit)
            )

            outlier_mask = outlier_mask.fillna(False)

            method_type = "Numeric"

            print("Data Type: Numeric")
            print("Skewness:", series.skew())
            print("Lower Limit:", lower_limit)
            print("Upper Limit:", upper_limit)

        # Identify categorical columns
        elif (
            pd.api.types.is_object_dtype(series) or
            isinstance(series.dtype, pd.StringDtype) or
            isinstance(series.dtype, pd.CategoricalDtype)
        ):

            # Identify rare categories
            frequencies = series.value_counts(normalize=True)

            rare_categories = frequencies[
                frequencies < rare_threshold
            ].index

            outlier_mask = series.isin(rare_categories)

            method_type = "Categorical"

            print("Data Type: Categorical")
            print("Rare Categories:", list(rare_categories))
            print("Frequency Threshold:", rare_threshold * 100, "%")

        else:

            print("Unsupported data type. Skipping column.")
            continue

        total = len(cleaned_df)
        flagged = int(outlier_mask.sum())

        display_report(column, flagged, total)

        # No outliers found
        if flagged == 0:
            print("No unusual values detected.")
            continue

        # Stakeholder confirmation
        stakeholder = get_yes_no(
            "\nHas the stakeholder confirmed these records are incorrect? (Y/N): "
        )

        if stakeholder == 'y':

            cleaned_df = cleaned_df.loc[~outlier_mask].copy()

            print("Confirmed incorrect records removed.")

            continue

        # Ask for manual or automatic method
        manual = get_yes_no(
            "\nDo you want to choose the handling method? (Y/N): "
        )

        if manual == 'y':

            if method_type == "Numeric":

                allowed_methods = ['mean', 'median', 'mode', 'iqr']

            else:

                allowed_methods = ['mode', 'other', 'remove']

            while True:

                method = input(
                    f"Choose method {allowed_methods}: "
                ).strip().lower()

                if method in allowed_methods:
                    break

                print("Invalid method. Try again.")

        else:

            # Automatic method selection
            if method_type == "Numeric":

                skewness = series.skew()

                print("\nDescriptive Statistics:")
                print(series.describe())

                if abs(skewness) > 1:
                    method = 'median'
                else:
                    method = 'mean'

            else:

                method = 'other'

            print("\nAutomatically selected method:", method)

        # Apply selected method
        if method == 'mean':

            replacement = series.mean()

            cleaned_df.loc[outlier_mask, column] = replacement

        elif method == 'median':

            replacement = series.median()

            cleaned_df.loc[outlier_mask, column] = replacement

        elif method == 'mode':

            replacement = series.mode().iloc[0]

            cleaned_df.loc[outlier_mask, column] = replacement

        elif method == 'other':

            cleaned_df.loc[outlier_mask, column] = 'Other'

        elif method == 'iqr' or method == 'remove':

            cleaned_df = cleaned_df.loc[~outlier_mask].copy()

        print("Applied Method:", method)

    # Final validation
    print("\n\n========== FINAL VALIDATION ==========")

    print("Original Shape:", df.shape)
    print("Final Shape:", cleaned_df.shape)
    print("Rows Removed:", len(df) - len(cleaned_df))

    print("\nMissing Values:")
    print(cleaned_df[columns].isna().sum())

    print("\nFinal Data Types:")
    print(cleaned_df[columns].dtypes)

    print("\nProcessing completed.")

    return cleaned_df