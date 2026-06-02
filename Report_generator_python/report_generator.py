import pandas as pd
import matplotlib.pyplot as plt
import sys
import os

def clean_data(df):
    # Remove duplicates
    df = df.drop_duplicates()
    # Remove rows with missing salesperson or product
    df = df.dropna(subset=["Salesperson", "Product", "Sales", "Date"])
    # Strip extra spaces
    df["Salesperson"] = df["Salesperson"].str.strip()
    df["Product"] = df["Product"].str.strip()
    # Ensure Sales is numeric
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce").fillna(0)
    # Convert Date to datetime
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    return df

def generate_report(input_file, output_file):
    # Load file (Excel or CSV)
    if input_file.endswith(".xlsx"):
        df = pd.read_excel(input_file)
    elif input_file.endswith(".csv"):
        df = pd.read_csv(input_file)
    else:
        print("❌ Unsupported file format. Use .xlsx or .csv")
        return

    # Clean data
    df_clean = clean_data(df)

    # Save cleaned data
    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        df_clean.to_excel(writer, sheet_name="Cleaned_Data", index=False)

        # Sales by Salesperson
        sales_by_person = df_clean.groupby("Salesperson")["Sales"].sum().reset_index()
        sales_by_person.to_excel(writer, sheet_name="Sales_by_Salesperson", index=False)

        # Sales by Product
        sales_by_product = df_clean.groupby("Product")["Sales"].sum().reset_index()
        sales_by_product.to_excel(writer, sheet_name="Sales_by_Product", index=False)

        # Sales by Month
        df_clean["Month"] = df_clean["Date"].dt.to_period("M")
        sales_by_month = df_clean.groupby("Month")["Sales"].sum().reset_index()
        sales_by_month.to_excel(writer, sheet_name="Sales_by_Month", index=False)

    # Create charts
    plt.figure(figsize=(8, 6))
    plt.bar(sales_by_person["Salesperson"], sales_by_person["Sales"])
    plt.title("Sales by Salesperson")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("sales_by_salesperson.png")
    plt.close()

    plt.figure(figsize=(8, 6))
    plt.pie(sales_by_product["Sales"], labels=sales_by_product["Product"], autopct="%1.1f%%")
    plt.title("Sales by Product")
    plt.tight_layout()
    plt.savefig("sales_by_product.png")
    plt.close()

    plt.figure(figsize=(8, 6))
    plt.plot(sales_by_month["Month"].astype(str), sales_by_month["Sales"], marker="o")
    plt.title("Sales by Month")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("sales_by_month.png")
    plt.close()

    print(f"✅ Report generated successfully: {output_file}")
    print("📊 Charts saved as PNG files in the same folder.")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 report_generator.py <input_file> <output_file>")
    else:
        input_file = sys.argv[1]
        output_file = sys.argv[2]
        generate_report(input_file, output_file)
