# 🌧️ Monthly Rainfall Data Analyzer

A lightweight, interactive command-line Python application for analyzing, summarizing, and visualizing monthly rainfall data from a CSV file.

## ✨ Features

- **Automated Data Cleaning:** Automatically strips whitespace, validates numeric rainfall values, removes invalid/negative entries, and deduplicates months with user warnings.
- **Statistical Summary:** Calculates total, mean, standard deviation, minimum, and maximum rainfall, while identifying months exceeding the heavy rainfall threshold (`200 mm`).
- **Threshold Filtering:** Displays a detailed breakdown of months with heavy rainfall.
- **Average Comparison:** Compares each month's rainfall against the dataset's overall average (`Above`, `Below`, or `Equal to`).
- **Data Visualization:** Generates a clean bar chart using `matplotlib` with a dashed threshold indicator line.

---

## 🛠️ Prerequisites

Ensure you have **Python 3.8+** installed along with the required libraries:

```bash
pip install pandas numpy matplotlib
```

---

## 📂 Project Structure

```text
rainfall-analyzer/
├── rainfall_analyzer.py   # Main Python script
├── rainfall.csv           # Input dataset (must be in the same directory)
└── README.md              # Project documentation
```

### CSV Format (`rainfall.csv`)

Place a `rainfall.csv` file in the same directory as the script with the following columns:

```csv
Month,Rainfall_mm
January,18.5
February,22.0
March,15.2
April,12.8
May,30.4
June,185.6
July,340.2
August,310.8
September,215.4
October,65.0
November,14.5
December,10.2
```

---

## 🚀 Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/rainfall-analyzer.git
   cd rainfall-analyzer
   ```

2. Run the script:
   ```bash
   python rainfall_analyzer.py
   ```

3. Use the interactive menu to explore your data:
   ```text
   1. Stats | 2. Heavy | 3. Compare | 4. Chart | 5. Exit
   Choice:
   ```

---

## ⚙️ Configuration

You can customize the heavy rainfall threshold by modifying the `THRESHOLD` constant at the top of the script:

```python
THRESHOLD = 200  # Rainfall in millimeters (mm)
```

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).# rainfall-data-analyzer
