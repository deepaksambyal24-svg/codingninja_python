Student Data Analysis and Visualization
Project Overview
This project explores student data using Python, Pandas, Matplotlib and Seaborn. It examines average study time across family-size categories and the distribution of student ages.
Tools and Libraries
Python
Pandas
NumPy
Matplotlib
Seaborn
Dataset
`student_data.csv` — student information used for the analysis.
Visualizations
1. Average Study Time by Family Size
Compares average study time across family-size categories.
![Average Study Time by Family Size](images/average_study_time.png)
2. Number of Students by Age
Shows the number of students in each age group using a bar chart.
![Student Age Distribution](images/student_age_distribution.png)
3. Student Age Histogram
Displays the frequency distribution of student ages using a histogram.
![Student Age Histogram](images/student_age_histogram.png)
Key Learning Outcomes
Loading CSV data with Pandas.
Grouping data and calculating averages with `groupby()` and `mean()`.
Counting category frequencies with `value_counts()`.
Visualizing categorical data with bar charts.
Understanding numerical distributions with histograms.
Customizing plots using Matplotlib and Seaborn.
Project Structure
```text
student_project/
├── student_data.csv
├── student_analysis.py
├── README.md
└── images/
    ├── average_study_time.png
    ├── student_age_distribution.png
    └── student_age_histogram.png
```
How to Run
Install the required libraries:
```bash
pip install pandas numpy matplotlib seaborn
```
Run the Python script from the folder containing `student_data.csv`:
```bash
python student_analysis.py
```
Author
A practical Python data-analysis project focused on exploratory data analysis and visualization.
