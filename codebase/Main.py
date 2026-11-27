from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

CSV_FILE = Path(__file__).with_name("rainfall.csv")
THRESHOLD = 200

def load_data():
    try:
        df = pd.read_csv(CSV_FILE)
        df = df[["Month", "Rainfall_mm"]].copy()
        df["Month"] = df["Month"].astype(str).str.strip()
        df["Rainfall_mm"] = pd.to_numeric(df["Rainfall_mm"], errors="coerce")
        
        # Drop invalid rows and duplicate months
        valid = df["Month"].ne("") & df["Month"].ne("nan") & (df["Rainfall_mm"] >= 0)
        if (~valid).any():
            print(f"Warning: {(~valid).sum()} invalid row(s) removed.")
            
        df = df[valid].drop_duplicates(subset="Month").reset_index(drop=True)
        return df if not df.empty else None
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return None

def show_statistics(df):
    r = df["Rainfall_mm"]
    heavy = df.loc[r > THRESHOLD, "Month"].tolist()
    print(f"\n--- RAINFALL SUMMARY ({len(df)} months) ---")
    print(f"Total: {r.sum():.2f} mm | Mean: {r.mean():.2f} mm | Std Dev: {np.std(r):.2f} mm")
    print(f"Max:   {r.max():.2f} mm | Min:  {r.min():.2f} mm")
    print(f"Heavy (> {THRESHOLD} mm): {', '.join(heavy) if heavy else 'None'}\n")

def show_heavy_rainfall(df):
    heavy = df[df["Rainfall_mm"] > THRESHOLD]
    print(f"\nHeavy rainfall (> {THRESHOLD} mm):")
    if heavy.empty:
        print("None")
    else:
        for _, row in heavy.iterrows():
            print(f"- {row['Month']}: {row['Rainfall_mm']:.2f} mm")

def compare_with_average(df):
    avg = df["Rainfall_mm"].mean()
    print(f"\nAverage: {avg:.2f} mm")
    for _, row in df.iterrows():
        val = row["Rainfall_mm"]
        status = "Above" if val > avg else "Below" if val < avg else "Equal to"
        print(f"{row['Month']:<10} {val:>8.2f} mm  ({status} average)")

def plot_rainfall(df):
    plt.figure(figsize=(8, 4))
    plt.bar(df["Month"], df["Rainfall_mm"], color="skyblue")
    plt.axhline(THRESHOLD, color="red", linestyle="--", label=f"Threshold ({THRESHOLD} mm)")
    plt.title("Monthly Rainfall Analysis")
    plt.xlabel("Month")
    plt.ylabel("Rainfall (mm)")
    plt.xticks(rotation=30)
    plt.grid(axis="y", linestyle=":")
    plt.legend()
    plt.tight_layout()
    plt.show()

def main():
    df = load_data()
    if df is None:
        return print("No valid data to analyze.")

    print("\n--- RAINFALL DATA ANALYZER ---\n", df.to_string(index=False))

    actions = {
        "1": show_statistics,
        "2": show_heavy_rainfall,
        "3": compare_with_average,
        "4": plot_rainfall
    }

    while True:
        choice = input("\n1. Stats | 2. Heavy | 3. Compare | 4. Chart | 5. Exit\nChoice: ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        elif choice in actions:
            actions[choice](df)
        else:
            print("Invalid choice (1-5).")

if __name__ == "__main__":
    main()