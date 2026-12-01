# Project 02: Data Visualization with Matplotlib & Seaborn

A complete data visualization project exploring restaurant billing and tipping patterns using Seaborn's `tips` dataset (244 meal records).

## Repository Structure

```text
tips-visualization-project/
├── notebooks/
│   └── tips_visualization.ipynb       # Complete Jupyter/Colab notebook with step-by-step charts & notes
├── src/
│   └── generate_charts.py             # Standalone Python script to generate & save all charts (150 DPI)
├── takeaways.md                       # Ready-to-submit written takeaways for every chart
├── requirements.txt                   # Required Python dependencies
└── README.md                          # Project overview and setup instructions
```

## Visual Design Choices
* **Finding-Driven Titles:** Every chart title states the key analytical takeaway rather than just listing variable names.
* **Color-Blind Safe Palette:** Uses Seaborn's `colorblind` palette (`#0072B2` Blue and `#D55E00` Vermilion/Orange) and avoids red-green combinations.
* **Honest Axes & Clean Layout:** Numerical axes start at `0` so magnitudes are never distorted, and `plt.tight_layout()` prevents overlapping labels.

## Setup & Usage

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate all chart images (`tips_overview.png` + 4 individual charts at 150 DPI):**
   ```bash
   python src/generate_charts.py
   ```

3. **Run the Jupyter / Colab Notebook:**
   ```bash
   jupyter notebook notebooks/tips_visualization.ipynb
   ```
