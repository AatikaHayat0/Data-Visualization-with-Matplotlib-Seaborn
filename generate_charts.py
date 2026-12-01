"""
Data Visualization with Matplotlib & Seaborn on the Tips Dataset
Generates individual charts and a combined 2x2 dashboard image at 150 DPI.
"""

import os
import seaborn as sns
import matplotlib.pyplot as plt


def main():
    os.makedirs("images", exist_ok=True)

    # Load dataset and apply a consistent, color-blind-friendly theme
    tips = sns.load_dataset("tips")
    sns.set_theme(style="whitegrid", palette="colorblind")

    median_bill = tips["total_bill"].median()
    day_order = ["Thur", "Fri", "Sat", "Sun"]
    corr_matrix = tips.select_dtypes("number").corr().round(2)

    # --- Individual Chart 1: Histogram ---
    fig1, ax1 = plt.subplots(figsize=(8, 5))
    sns.histplot(data=tips, x="total_bill", bins=20, kde=True, color="#0072B2", ax=ax1)
    ax1.axvline(median_bill, color="#D55E00", linestyle="--", linewidth=1.8, label=f"Median: ${median_bill:.2f}")
    ax1.set_title("Most restaurant bills fall between $13 and $24", fontsize=12, fontweight="bold")
    ax1.set_xlabel("Total Bill (USD)")
    ax1.set_ylabel("Number of Meals")
    ax1.set_xlim(0, 55)
    ax1.legend()
    plt.tight_layout()
    plt.savefig("images/1_bill_distribution_hist.png", dpi=150)
    plt.close(fig1)

    # --- Individual Chart 2: Box Plot ---
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=tips, x="day", y="tip", order=day_order, hue="day", palette="colorblind", legend=False, ax=ax2)
    ax2.set_title("Sunday diners leave the highest median tip ($3.15)", fontsize=12, fontweight="bold")
    ax2.set_xlabel("Day of the Week")
    ax2.set_ylabel("Tip Amount (USD)")
    ax2.set_ylim(0, 11)
    plt.tight_layout()
    plt.savefig("images/2_tips_by_day_boxplot.png", dpi=150)
    plt.close(fig2)

    # --- Individual Chart 3: Scatter Plot ---
    fig3, ax3 = plt.subplots(figsize=(8, 5))
    sns.scatterplot(
        data=tips,
        x="total_bill",
        y="tip",
        hue="time",
        style="time",
        palette={"Lunch": "#0072B2", "Dinner": "#D55E00"},
        s=70,
        alpha=0.85,
        ax=ax3,
    )
    ax3.set_title("Larger bills consistently lead to higher tips across Lunch & Dinner", fontsize=12, fontweight="bold")
    ax3.set_xlabel("Total Bill (USD)")
    ax3.set_ylabel("Tip Amount (USD)")
    ax3.set_xlim(0, 55)
    ax3.set_ylim(0, 11)
    ax3.legend(title="Meal Time")
    plt.tight_layout()
    plt.savefig("images/3_bill_vs_tip_scatter.png", dpi=150)
    plt.close(fig3)

    # --- Individual Chart 4: Correlation Heatmap ---
    fig4, ax4 = plt.subplots(figsize=(7, 5))
    sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="Blues", vmin=0, vmax=1, cbar_kws={"label": "Correlation (r)"}, ax=ax4)
    ax4.set_title("Total bill and tip share the strongest positive correlation (r = 0.68)", fontsize=11, fontweight="bold")
    plt.tight_layout()
    plt.savefig("images/4_correlation_heatmap.png", dpi=150)
    plt.close(fig4)

    # --- Combined 2x2 Dashboard ---
    fig, axes = plt.subplots(2, 2, figsize=(13, 9.5))
    fig.suptitle("Restaurant Tips Analysis: Key Patterns in Billing & Tipping", fontsize=15, fontweight="bold", y=0.98)

    sns.histplot(data=tips, x="total_bill", bins=20, kde=True, color="#0072B2", ax=axes[0, 0])
    axes[0, 0].axvline(median_bill, color="#D55E00", linestyle="--", linewidth=1.8, label=f"Median: ${median_bill:.2f}")
    axes[0, 0].set_title("Most restaurant bills fall between $13 and $24", fontsize=12, fontweight="bold", pad=10)
    axes[0, 0].set_xlabel("Total Bill (USD)", fontsize=10)
    axes[0, 0].set_ylabel("Number of Meals", fontsize=10)
    axes[0, 0].set_xlim(0, 55)
    axes[0, 0].legend(frameon=True)

    sns.boxplot(data=tips, x="day", y="tip", order=day_order, hue="day", palette="colorblind", legend=False, ax=axes[0, 1])
    axes[0, 1].set_title("Sunday diners leave the highest median tip ($3.15)", fontsize=12, fontweight="bold", pad=10)
    axes[0, 1].set_xlabel("Day of the Week", fontsize=10)
    axes[0, 1].set_ylabel("Tip Amount (USD)", fontsize=10)
    axes[0, 1].set_ylim(0, 11)

    sns.scatterplot(
        data=tips,
        x="total_bill",
        y="tip",
        hue="time",
        style="time",
        palette={"Lunch": "#0072B2", "Dinner": "#D55E00"},
        s=65,
        alpha=0.85,
        ax=axes[1, 0],
    )
    axes[1, 0].set_title("Larger bills consistently lead to higher tips across Lunch & Dinner", fontsize=12, fontweight="bold", pad=10)
    axes[1, 0].set_xlabel("Total Bill (USD)", fontsize=10)
    axes[1, 0].set_ylabel("Tip Amount (USD)", fontsize=10)
    axes[1, 0].set_xlim(0, 55)
    axes[1, 0].set_ylim(0, 11)
    axes[1, 0].legend(title="Meal Time", frameon=True)

    sns.heatmap(
        corr_matrix,
        annot=True,
        fmt=".2f",
        cmap="Blues",
        vmin=0,
        vmax=1,
        cbar_kws={"label": "Correlation Coefficient (r)"},
        ax=axes[1, 1],
    )
    axes[1, 1].set_title("Total bill and tip share the strongest positive correlation (r = 0.68)", fontsize=12, fontweight="bold", pad=10)
    axes[1, 1].tick_params(axis="x", rotation=0)
    axes[1, 1].tick_params(axis="y", rotation=0)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig("images/tips_overview.png", dpi=150)
    plt.close(fig)
    print("All charts generated and saved in images/ at 150 DPI.")


if __name__ == "__main__":
    main()
