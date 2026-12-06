# Superstore Sales and Profit Analysis

An exploratory analysis of Superstore order data to understand where sales are coming from, which products and regions are making or losing money, and how discounts and shipping relate to profit.

**Author:** Deepak Sambyal  
**Email:** deepaksambyal24@gmail.com  
**IDE:** PyCharm

---

## 1. Project overview

The aim of this project was to take the raw Superstore data, prepare it for analysis, and use charts to answer practical business questions. I looked at product performance, customer segments, shipping, state-wise results, discounts, and changes in sales over time.

The analysis was completed in Python using the Superstore dataset. The cleaned working data contains 9,997 records.

## 2. Tools and libraries

- **Python** – main programming language
- **Pandas** – reading, cleaning, grouping and analysing data
- **NumPy** – numerical calculations and conditional operations
- **Matplotlib** – charts and visual presentation
- **Seaborn** – statistical charts and heatmaps
- **Plotly** – interactive state-level map
- **SciPy** – statistical calculations
- **PyCharm** – development environment (IDE)

## 3. Data preparation

Before analysing the data, I worked through the following steps:

1. Loaded the CSV file and checked its columns, data types and overall structure.
2. Checked for duplicate records and removed duplicate rows.
3. Reviewed missing values and handled selected missing entries.
4. Standardised date columns and checked that shipping dates did not fall before order dates.
5. Cleaned state names and converted them to state abbreviations for easier comparison and mapping.
6. Reviewed numeric columns and their data types.
7. Created additional fields to support the analysis.

Some of the new fields included:

- **Days to Ship** – number of days between the order date and ship date.
- **Shipping Urgency** – a grouping based on the number of days to ship.
- **Original Price** – estimated price before the recorded discount.
- **Discount Price / Total Discount** – calculated discount-related values.
- **Days Since Last Order** – time between orders for the same customer.
- **Customer-level totals** – customer sales, quantity and discount summaries.

The date corrections and shipping urgency groups are based on the rules used in this project. They should be treated as working assumptions rather than verified business rules.

## 4. Main analysis and findings

### 4.1 Sales and profit over the years

Sales increased strongly after 2015. Annual sales were approximately:

| Year | Total sales |
|---|---:|
| 2014 | $2.47 million |
| 2015 | $2.38 million |
| 2016 | $3.05 million |
| 2017 | $3.59 million |

Profit also improved from about $223,000 in 2014 to about $470,000 in 2016. It then eased to approximately $445,000 in 2017, even though sales continued to rise.

**What this tells me:** Higher sales do not always mean higher profit. The business should look at the reasons profit softened in 2017, including discounts, product mix and regional performance.

### 4.2 Product performance

The Canon imageCLASS 2200 Advanced Copier was the strongest product in the profitable-products chart, with profit of roughly $104,000. The Hewlett Packard LaserJet 3310 Copier was next, at around $44,000.

The largest losses in the loss-making-products chart came from the Cubify CubeX 3D Printer Double Head Print and the Chromcraft Bull-Nose Wood Oval Conference Tables & Bases. Several printers and binding products also appeared among the loss-making products.

**What this tells me:** A small number of products contribute a large amount of profit, while some products repeatedly appear among the biggest losses. These loss-making products deserve a closer review of selling price, cost, discount and demand before any decision is made to change or discontinue them.

### 4.3 Profit by category and customer segment

Technology generated the highest profit in each customer segment shown:

- Consumer: about $342,860
- Corporate: about $227,239
- Home Office: about $141,533

Office Supplies also performed well, with profit of about $281,887 from Consumer customers. Furniture had much lower profit in comparison, particularly in the Home Office segment (about $25,818).

**What this tells me:** Technology is the strongest category in this comparison. Furniture may need a closer look at product costs, pricing and discounts, especially for Home Office customers.

### 4.4 Discounts and profit

The discount-versus-profit chart shows that high discounts are often associated with lower profit. At discount levels of 60% to 80%, the plotted orders are mostly below zero profit. At lower discount levels, results are mixed, and some orders earn much higher profit.

**What this tells me:** Large discounts should be reviewed carefully. The business could check whether discounts above 40% are helping sales enough to justify the reduction in profit. This chart shows an association; it does not by itself prove that the discount caused a loss.

### 4.5 Shipping urgency and shipping mode

The shipping urgency chart shows:

- Standard: 67.7% of orders
- Urgent: 27.1%
- Immediate: 5.2%

In the regional shipping-mode chart, Standard Class has the highest total profit across all four regions. The West and East contribute the largest Standard Class profits. Same Day shipping shows a small loss in the South, while it is profitable in the other regions shown.

**What this tells me:** Standard Class is an important contributor to profit. The South's Same Day result is worth checking at order level to understand whether shipping cost or the products being shipped are affecting the result.

### 4.6 State-wise sales and profit

California and New York lead the state-wise sales chart. Texas is also among the higher-sales states, but its total profit is strongly negative in the profitability chart.

The largest positive state profits are shown for California and New York. Texas, Pennsylvania, Ohio and Illinois are among the largest loss-making states in the chart.

**What this tells me:** High sales do not guarantee good profit. Texas is a clear example: it has substantial sales but a large overall loss. The business should investigate product mix, discounts and order-level costs in the loss-making states.

The map provides a useful view of sales by state. The bar chart is more useful for comparing exact profit differences, including negative values.

### 4.7 Sales and profit relationship

The scatter plots show a general upward relationship: orders with higher sales often have higher profit. However, there is a wide spread of results, and some high-sales orders still make a loss.

**What this tells me:** Sales value alone is not enough to judge an order. Profit should be checked alongside sales, discount and product details.

### 4.8 Monthly order pattern

November and December have the highest order counts in the monthly chart, followed by September. January and February have the lowest counts.

**What this tells me:** Order activity is stronger towards the end of the year. This pattern can help with planning stock and staffing, although the chart combines the available years and does not explain why the seasonal pattern occurs.

### 4.9 Shipping days and profit distribution

The violin chart compares profit distributions across the number of days taken to ship. Most observations are concentrated close to zero, while a smaller number of orders have very large positive or negative profit values. The spread differs by shipping duration.

**What this tells me:** Profit varies considerably within each shipping duration. The chart does not show that taking longer to ship causes higher or lower profit; product and order differences may also explain the variation.

### 4.10 State encoding and correlation

The analysis included a correlation value of approximately -0.017 between an encoded state column and total profit. This value should not be interpreted as evidence that state has no relationship with profit. State names are categories, and assigning numbers to them creates an arbitrary order. A correlation calculated from those codes is not a meaningful measure of the relationship.

For state comparisons, the state-wise sales and profitability charts are more appropriate.

## 5. Overall business takeaways

1. Sales grew considerably from 2015 to 2017, but profit did not rise at the same pace in the final year.
2. Technology is the strongest category in the category-and-segment comparison.
3. A small group of products generates high profit, while some products create substantial losses.
4. High discount levels are frequently seen alongside negative profit and should be reviewed.
5. Standard Class accounts for the largest share of shipping urgency groups and contributes the highest shipping-mode profit across regions.
6. California and New York perform strongly, while Texas needs attention because of its high sales and large negative profit.
7. November, December and September are the busiest months in the monthly order chart.

These findings point to areas worth investigating. They are not, on their own, proof of the reasons behind a profit or loss.

## 6. Charts and screenshots

The README is set up to display the project charts below. Save the chart screenshots in an **images** folder inside this project, using the filenames shown here. The images will appear on GitHub once those files have been added and pushed.

| Screenshot file | Chart |
|---|---|
| `yearly_sales_profit.png` | Yearly Sales and Profit Trends |
| `top_profitable_products.png` | Top 10 Most Profitable Products |
| `top_loss_making_products.png` | Top 10 Loss-Making Products |
| `category_segment_profit.png` | Total Profit by Category and Customer Segment |
| `discount_profit.png` | Impact of Discounts on Profitability |
| `shipping_urgency.png` | Distribution of Orders by Shipping Urgency |
| `shipping_mode_region.png` | Shipping Mode Profitability Across Regions |
| `state_sales.png` | Total Sales by US State |
| `state_profit.png` | State-wise Profitability |
| `sales_profit_scatter.png` | Sales vs Profit with Regression Line |
| `sales_profit_distribution.png` | Sales and Profit Distribution |
| `monthly_orders.png` | Monthly Order Frequency |
| `profit_by_shipping_days.png` | Distribution of Total Profit by Days to Ship |
| `state_sales_map.png` | Total Sales by US State – Map |
| `original_discounted_price.png` | Original Price vs Discounted Price by Category |

### Selected charts

#### Yearly sales and profit
![Yearly Sales and Profit Trends](images/yearly_sales_profit.png)

#### Top profitable products
![Top 10 Most Profitable Products](images/top_profitable_products.png)

#### Top loss-making products
![Top 10 Loss-Making Products](images/top_loss_making_products.png)

#### Profit by category and customer segment
![Total Profit by Category and Customer Segment](images/category_segment_profit.png)

#### Impact of discounts on profit
![Impact of Discounts on Profitability](images/discount_profit.png)

#### Shipping urgency
![Distribution of Orders by Shipping Urgency](images/shipping_urgency.png)

#### Shipping mode profitability across regions
![Shipping Mode Profitability Across Regions](images/shipping_mode_region.png)

#### State-wise sales
![Total Sales by US State](images/state_sales.png)

#### State-wise profitability
![State-wise Profitability](images/state_profit.png)

#### Sales and profit relationship
![Sales vs Profit with Regression Line](images/sales_profit_scatter.png)

#### Monthly order frequency
![Monthly Order Frequency](images/monthly_orders.png)

#### Profit by shipping days
![Distribution of Total Profit by Days to Ship](images/profit_by_shipping_days.png)

#### Sales by state map
![Total Sales by US State Map](images/state_sales_map.png)

#### Original price and discounted price
![Original Price vs Discounted Price by Category](images/original_discounted_price.png)

## 7. Project files

- `prob.py` – main analysis script
- `inspect_column.py` – helper for inspecting selected columns
- `remove_outliers.py` and `broader_remove_outlier.py` – outlier review functions
- `dictionary_problem.py` – dictionary-related practice and logic
- `show_problem_function.py` – helper function
- `state_abbr_dict.py` – state abbreviation mapping
- `superstore_data.csv` – dataset used in the project
- `requirements.txt` – Python package list

## 8. How to run the project

1. Clone or download this repository.
2. Open the project folder in PyCharm.
3. Create and activate a Python virtual environment.
4. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the main analysis file:

   ```bash
   python prob.py
   ```

## 9. Author

**Deepak Sambyal**  
Email: deepaksambyal24@gmail.com  
IDE: PyCharm
