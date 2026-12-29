🍽️ Tips Dataset – Exploratory Data Analysis & Visualization
A Python data analysis project exploring restaurant tipping patterns using the Tips dataset. The project uses Pandas for data handling and Matplotlib and Seaborn to create visualizations that help identify patterns in customer visits, bills, tips, gender, and dining time.
📌 Project Objectives
Explore customer visits across different days of the week.
Compare average tips by day.
Examine the gender distribution of customers.
Study the relationship between total bills and tips.
Compare average bills by day and gender.
Understand correlations between numerical variables.
Visualize gender distribution separately for each day.
🧰 Tools & Technologies
Python
Pandas
Matplotlib
Seaborn
NumPy (available for numerical operations)
📁 Project Structure
```text
tips-data-analysis/
│
├── tips.csv
├── tips\_analysis.py
├── README.md
└── images/
    ├── customer\_count\_by\_day.webp
    ├── average\_tip\_by\_day.webp
    ├── gender\_distribution.webp
    ├── bill\_vs\_tip\_custom\_scatter.webp
    ├── bill\_vs\_tip\_seaborn\_scatter.webp
    ├── average\_bill\_by\_day\_and\_gender.webp
    ├── bill\_vs\_tip\_by\_time\_and\_gender.webp
    ├── tips\_correlation\_heatmap.webp
    └── gender\_distribution\_by\_day.webp
```
📊 Visualizations & Key Observations
1. Customer Count by Day
Shows the number of customers recorded on each day. In this dataset, Saturday has the highest customer count, followed by Sunday and Thursday.
![Customer Count by Day](images/customer_count_by_day.webp)
2. Average Tips by Day
Compares the average tip amount across the days represented in the dataset. Sunday has the highest average tip among the displayed days.
![Average Tips by Day](images/average_tip_by_day.webp)
3. Overall Gender Distribution
A pie chart showing the proportion of male and female customers in the dataset.
![Gender Distribution](images/gender_distribution.webp)
4. Total Bill vs Tip – Matplotlib
A scatter plot created with Matplotlib. Colour represents gender and marker shape represents whether the visit was for lunch or dinner.
![Custom Scatter Plot](images/bill_vs_tip_custom_scatter.webp)
5. Total Bill vs Tip – Seaborn
A Seaborn scatter plot showing the relationship between total bill and tip, with gender and dining time used to distinguish observations.
![Seaborn Scatter Plot](images/bill_vs_tip_seaborn_scatter.webp)
6. Average Total Bill by Day and Gender
Compares average total bills across days, grouped by gender. The error bars show variation/uncertainty around the estimated averages.
![Average Bill by Day and Gender](images/average_bill_by_day_and_gender.webp)
7. Total Bill vs Tip by Time and Gender
Another view of the bill-tip relationship, using colour and marker style to distinguish dining time and gender.
![Bill vs Tip by Time and Gender](images/bill_vs_tip_by_time_and_gender.webp)
8. Correlation Matrix
A heatmap displaying correlations among `total\_bill`, `tip`, and `size`. The displayed results suggest a positive relationship between total bill and tip.
![Correlation Heatmap](images/tips_correlation_heatmap.webp)
9. Gender Distribution by Day
Four pie charts comparing the gender distribution on each day in the dataset.
![Gender Distribution by Day](images/gender_distribution_by_day.webp)
⚙️ How to Run the Project
Clone or download this repository.
Make sure `tips.csv` and the Python script are in the project directory.
Install the required libraries:
```bash
   pip install pandas matplotlib seaborn numpy
   ```
Run the Python script:
```bash
   python tips\_analysis.py
   ```
📝 Skills Demonstrated
Loading and exploring CSV data with Pandas.
Using `value\_counts()`, `groupby()`, and aggregation.
Creating bar charts, pie charts, scatter plots, and heatmaps.
Customizing chart titles, labels, legends, markers, and layouts.
Comparing groups using Seaborn's `barplot()` and `scatterplot()`.
Calculating and visualizing correlation between numerical variables.
🎯 Project Outcome
This project demonstrates practical exploratory data analysis (EDA) and data visualization using Python. It provides a foundation for communicating insights from a dataset through clear and informative charts.
---
Author: Deepak  
Focus: Python | Data Analysis | Data Visualization
