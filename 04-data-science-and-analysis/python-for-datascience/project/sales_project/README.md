# 📊 Customer, Product & Purchase Data Analysis

### Exploratory Data Analysis and Data Visualization Using Python

<p align="center">
  <b>Turning Raw Data into Meaningful Insights</b>
</p>

---

## 🚀 Project Overview

This project explores customer demographics, product information, and purchase transactions using Python.

The objective is to understand customer distribution, purchasing patterns, monthly spending trends, product costs, and data distributions through exploratory data analysis (EDA) and effective visualizations.

Using Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn, I performed data manipulation, aggregation, statistical exploration, and visualization to transform raw datasets into meaningful analytical insights.

---

## 🛠️ Technology Stack

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white">
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white">
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge">
  <img src="https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge">
</p>

---

## 📂 Dataset Description

The project uses three datasets:

| Dataset | Description |
|---|---|
| Customers.csv | Customer information, gender and city |
| Products.csv | Product information, company and cost |
| Purchase.csv | Purchase transactions, dates and amounts |

---

# 📈 Data Visualization Gallery

## 1. Basic Line Plot – Prime Numbers

A simple line plot created to understand the fundamentals of Matplotlib, including line colours, titles, labels and legends.

![Simple Line Plot](images/simple_line_plot.png)

**Concepts:** `plt.plot()`, labels, title, legend and line colour.

---

## 2. Average Weight vs Height

A customized line visualization demonstrating markers, line styles, line width and figure dimensions.

![Weight vs Height](images/weight_height.png)

**Concepts:** Markers, marker size, line styles, grid and figure customization.

---

## 3. NumPy-Based Visualization

Generated numerical data using NumPy arrays and visualized a mathematical relationship.

![NumPy Visualization](images/numpy_plot.png)

**Concepts:** NumPy arrays, mathematical operations, customized ticks and plot formatting.

---

## 4. Customer Gender Distribution

A pie chart representing the gender distribution of customers.

![Gender Distribution](images/gender_distribution.png)

**Observations:**
- Male customers: 52.8%
- Female customers: 47.2%

**Concepts:** `value_counts()`, pie charts, percentage labels and chart customization.

---

## 5. Top 10 Cities by Customer Count

Identified and visualized the ten cities with the highest customer counts.

![Top 10 Cities](images/top_10_cities.png)

**Key observation:** Washington has the highest customer count among the displayed cities.

**Concepts:** `value_counts()`, `head()`, bar charts and sorting.

---

## 6. Monthly Customer Spending Analysis

Analysed monthly customer spending by extracting month information from purchase dates and aggregating transaction amounts.

![Monthly Spending](images/monthly_spending.png)

**Observations:**
- March shows the highest total spending in the displayed chart.
- Spending decreases considerably after March.
- The monthly trend helps identify changes in purchasing activity.

**Concepts:** `pd.to_datetime()`, `.dt.month`, `groupby()` and `sum()`.

---

## 7. Average Product Cost by Company

Compared the average product cost across companies using a bar chart.

![Average Cost](images/average_cost.png)

**Key observation:** Babbleopia has the highest average product cost among the five displayed companies.

**Concepts:** `groupby()`, `mean()`, `sort_values()` and bar chart visualization.

---

## 8. Purchase Amount Distribution – Boxplot

Used a boxplot to explore the distribution of purchase amounts and identify potential outliers.

![Purchase Amount Boxplot](images/purchase_boxplot.png)

**Observations:**
- The distribution shows several high-value outliers.
- The median represents the central purchase amount.
- The box and whiskers help understand the spread of the data.

**Concepts:** Boxplot, median, quartiles, Interquartile Range (IQR) and outlier identification.

---

# 💡 Key Learning Outcomes

Through this project, I developed practical experience in:

- Loading and exploring CSV datasets using Pandas.
- Data manipulation and aggregation.
- Handling date and time information.
- Applying GroupBy operations.
- Performing exploratory data analysis.
- Creating line plots, bar charts, pie charts and boxplots.
- Understanding statistical distributions and potential outliers.
- Communicating analytical findings through visualizations.

---

# 📁 Project Structure

```text
sales_project/
│
├── Customers.csv
├── Products.csv
├── Purchase.csv
├── matplotlib_seaborn.py
├── README.md
│
└── images/
    ├── simple_line_plot.png
    ├── weight_height.png
    ├── numpy_plot.png
    ├── gender_distribution.png
    ├── top_10_cities.png
    ├── monthly_spending.png
    ├── average_cost.png
    └── purchase_boxplot.png
```

---

# ⚙️ How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Install the required libraries

```bash
pip install pandas numpy matplotlib seaborn
```

### 3. Run the Python file

```bash
python matplotlib_seaborn.py
```

Make sure all CSV datasets are available in the same project directory.

---

# 🔮 Future Improvements

- Perform deeper exploratory data analysis.
- Analyse customer purchasing behaviour.
- Explore relationships between product costs and purchase amounts.
- Create interactive visualizations using Plotly.
- Develop an interactive analytics dashboard using Streamlit.
- Generate automated analytical reports.

---

# 👨‍💻 About Me

I am an IT professional building my career in Data Analytics and Data Science.

My learning journey focuses on Python, SQL, data visualization, statistics, machine learning, and practical analytical projects.

I believe in learning by building real-world projects and continuously improving my problem-solving and analytical skills.

**Learning | Analysing | Building | Growing**

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.
