from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def box_plot_from_sample():
    # Sample data
    data = [12, 15, 14, 10, 18, 20, 22, 30, 25, 28, 35, 40, 45, 50, 55]
    # Create a box plot
    plt.boxplot(data)
    plt.title("Box Plot of Sample Data")
    plt.show()  

def single_box_plot_from_csv(column):
    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "dataPreparation" / "sampleData2.csv"
    data_from_csv = pd.read_csv(file_path)
    data_from_csv.columns = data_from_csv.columns.str.strip().str.replace('"', '')
    if column == "height":
        column_name = "Height(inches)"
    elif column == "weight":
        column_name = "Weight(lbs)"
    elif column == "age":
        column_name = "Age"
    numeric_cols = [column_name]
    for col in numeric_cols:
        data_from_csv[col] = pd.to_numeric(data_from_csv[col], errors="coerce")
    data = data_from_csv[numeric_cols].dropna()
    plt.figure(figsize=(10, 6))
    plt.boxplot([data[col] for col in numeric_cols],
            tick_labels=numeric_cols,
            patch_artist=True)
    plt.title("Boxplot of Player " + column)
    plt.ylabel("Value")
    plt.grid(True)
    plt.show()

def box_plot_multiple_numeric_from_csv():
    project_root = Path(__file__).resolve().parent.parent
    file_path = project_root / "dataPreparation" / "sampleData2.csv"
    data_from_csv = pd.read_csv(file_path)
    data_from_csv.columns = data_from_csv.columns.str.strip().str.replace('"', '')
    numeric_cols = ["Height(inches)", "Weight(lbs)", "Age"]
    for col in numeric_cols:
        data_from_csv[col] = pd.to_numeric(data_from_csv[col], errors="coerce")
    data = data_from_csv[numeric_cols].dropna()
    plt.figure(figsize=(10, 6))
    plt.boxplot([data[col] for col in numeric_cols],
            tick_labels=numeric_cols,
            patch_artist=True)
    plt.title("Boxplot of Player Height, Weight, and Age")
    plt.ylabel("Value")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    try:
        print("######-Generating Box Plot-######")
        print("1. Box Plot from Sample Data")
        print("2. Single Box Plot of Player from CSV")
        print("3. Box Plot of Player Height, Weight, and Age from CSV")
        choice = input("Enter 1, 2, or 3: ")    
        if choice == '1':
            box_plot_from_sample()
        elif choice == '2':
            try:
               print("######-Enter the column name for box plot-######")
               column_name = input("Enter height, weight or age: ")
               single_box_plot_from_csv(column_name)
            except:
                print(f"Please enter the right spelling")
        elif choice == '3':
            box_plot_multiple_numeric_from_csv()
        else:
            raise ValueError("Invalid choice. Please enter 1, 2, or 3.")
    except Exception as e:
        print(f"An error occurred: {e}")
