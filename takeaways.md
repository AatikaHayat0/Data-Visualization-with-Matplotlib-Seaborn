# Project 02: Written Takeaways — Data Visualization on Tips Dataset

## 1. Guiding Questions & Chart Selection
1. **How are total bills distributed across meals?** -> **Histogram** (shows the frequency distribution of a single continuous numerical variable).
2. **Do tip amounts differ depending on the day of the week?** -> **Box Plot** (compares medians, interquartile spreads, and outliers across categorical groups).
3. **Does a bigger total bill mean a bigger tip, and does meal time matter?** -> **Scatter Plot** (displays the relationship between two continuous variables, color-coded by meal time).
4. **Which numerical variables move together most strongly?** -> **Correlation Heatmap** (summarizes pairwise linear correlation coefficients across all numerical columns).

---

## 2. One-Line Takeaways for Each Chart
1. **Total Bill Distribution (Histogram):** Most restaurant bills are right-skewed and fall between **$13.35 and $24.13** (interquartile range), with a median bill of **$17.80**.
2. **Tips by Day of the Week (Box Plot):** Sunday diners leave the highest median tip at **$3.15** (compared to **$2.00** on Thursday), while Saturday shows the widest spread of high-tip outliers up to **$10.00**.
3. **Total Bill vs. Tip by Meal Time (Scatter Plot):** Larger total bills consistently lead to higher tips across both Lunch and Dinner, with Dinner accounting for the majority of high-bill, high-tip orders.
4. **Numerical Correlation Matrix (Heatmap):** **Total bill and tip** share the strongest positive linear correlation (**r = 0.68**), followed by **total bill and party size (r = 0.60)** and **tip and party size (r = 0.49)**.
