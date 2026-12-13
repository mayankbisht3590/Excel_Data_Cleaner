import pandas as pd
import os

def clean_excel(input_file):
    try:
        # Read Excel file
        df = pd.read_excel(input_file)

        original_rows = len(df)
        original_columns = len(df.columns)

        # Remove completely empty rows
        df.dropna(how="all", inplace=True)

        # Remove duplicate rows
        duplicates_removed = df.duplicated().sum()
        df.drop_duplicates(inplace=True)

        # Remove rows where all values are missing
        empty_rows_removed = original_rows - len(df) - duplicates_removed

        # Clean column names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        # Clean text values
        for column in df.select_dtypes(include="object").columns:
            df[column] = df[column].str.strip()

        # Fill missing values in text columns
        for column in df.select_dtypes(include="object").columns:
            df[column] = df[column].fillna("Not Available")

        # Create output file name
        output_file = "cleaned_" + os.path.basename(input_file)

        # Save cleaned Excel file
        df.to_excel(output_file, index=False)

        # Create report
        report = {
    "Original Rows": original_rows,
    "Cleaned Rows": len(df),
    "Duplicates Removed": duplicates_removed,
    "Original Columns": original_columns,
    "Output File": output_file
}

# Create report
        report_df = pd.DataFrame(
            list(report.items()),
            columns=["Metric", "Value"]
        )

        report_df.to_excel("cleaning_report.xlsx", index=False)

        print("\n===== CLEANING REPORT =====")
        for key, value in report.items():
            print(f"{key}: {value}")

        print("\nExcel file cleaned successfully!")

    except FileNotFoundError:
        print("Error: Input file not found.")

    except Exception as e:
        print("An error occurred:", e)


# Main program
print("===== EXCEL DATA CLEANER =====")

input_file = "data.xlsx"

clean_excel(input_file)