problems = {

    1: {
        "title": "Data Loading and Initial Exploration",
        "tasks": {
            "i": "Load the dataset into a pandas DataFrame.",
            "ii": "Explore the first few rows to understand the structure of the data.",
            "iii": "Check data types, summary statistics and unique values of each column.",
            "iv": "Identify obvious data quality issues or inconsistencies."
        }
    },

    2: {
        "title": "Handling Duplicates",
        "tasks": {
            "i": "Identify and remove duplicate rows in the dataset.",
            "ii": "Document the number of rows and distinct Order IDs affected."
        }
    },

    3: {
        "title": "Date Handling",
        "tasks": {
            "i": "Normalize Order Date and Ship Date columns to ensure consistent date formats.",
            "ii": "Extract the year from Order ID and compare it with the year in Order Date. Correct inconsistencies.",
            "iii": "Document the number of rows and distinct Order IDs affected."
        }
    },

    4: {
        "title": "Imputation of Missing Values",
        "tasks": {
            "i": "Impute missing values in Ship Mode using the calculated Days to Ship column.",
            "ii": "Calculate Days to Ship as the difference between Ship Date and Order Date. If Days to Ship is 0, set Ship Mode to Same Day. If it is 7, set Ship Mode to Standard Class.",
            "iii": "Impute missing values in the Quantity column using a method of your choice. Print the rationale for selecting the method.",
            "iv": "Document the number of rows and distinct Order IDs affected."
        }
    },

    5: {
        "title": "Data Masking and String Handling",
        "tasks": {
            "i": "Drop the Customer Name column to protect Personally Identifiable Information (PII).",
            "ii": "Create Customer Name Masked containing only the initials of the customer name. Note: Create this column before dropping Customer Name.",
            "iii": "Convert Postal Code from numeric to text format, ensuring all codes are 5 characters long. Add a leading zero wherever necessary."
        }
    },

    6: {
        "title": "Data Type Conversion",
        "tasks": {
            "i": "Convert Quantity and Sales Price columns from strings to their appropriate numeric types (int and float respectively)."
        }
    },

    7: {
        "title": "Handling Inconsistent Categorical Data",
        "tasks": {
            "i": "Clean the State column by replacing abbreviations with full state names (e.g., CA with California). Ensure all entries are corrected consistently."
        }
    },

    8: {
        "title": "Feature Engineering",
        "tasks": {
            "i": "Original Price: Calculate the price before any discount is applied.",
            "ii": "Total Sales: Calculate total revenue by multiplying Sales Price by Quantity.",
            "iii": "Total Profit: Calculate total profit by multiplying Profit by Quantity.",
            "iv": "Discount Price: Calculate the amount of discount applied based on Original Price and Discount.",
            "v": "Total Discount: Calculate the total discount value for the quantity sold.",
            "vi": "Create Shipping Urgency based on Days to Ship: 0 days = Immediate, 1–3 days = Urgent, more than 3 days = Standard.",
            "vii": "Create a column that calculates days since last order.",
            "viii": "Create a new dataset that stores total sales, quantity and discount per customer and merge these back into the original dataset."
        }
    },

    9: {
        "title": "Outlier Detection and Handling",
        "tasks": {
            "i": "Identify and handle outliers in the Sales Price column.",
            "ii": "Create a function called remove_outliers which takes the dataframe and the column name as parameters. Using the 3*IQR rule, detect and remove outliers and return the cleaned dataframe."
        }
    },

    10: {
        "title": "Customer Segmentation and Analysis",
        "tasks": {
            "i": "Calculate Customer Sales Quintile and Customer Profit Quintile based on total sales and total profit per Customer ID.",
            "ii": "Understand quintiles: Divide customers into five equal parts, each representing 20% of customers. Q5 represents the top 20% of sales or profit.",
            "iii": "Create a cross-grid (cross-tabulation) based on these two quintiles to analyze the relationship between customer sales and profitability."
        }
    },

    11: {
        "title": "Final Analysis and Dashboard Creation",
        "tasks": {

            "i": {
                "section": "Sales and Profit Analysis",
                "subtasks": {
                    "a": "Top 10 Most Profitable Products: Display products with the highest total profit using a bar chart.",
                    "b": "Top 10 Most Loss-Making Products: Display products with the highest total losses (negative profit) using a bar chart.",
                    "c": "Sales vs Profit Correlation: Visualize the correlation between Total Sales and Total Profit using a scatter plot and regression line.",
                    "d": "Joint Distribution of Sales and Profit: Create a joint plot to analyze the relationship between Total Sales and Total Profit across different products."
                }
            },

            "ii": {
                "section": "Customer Segmentation and Analysis",
                "subtasks": {
                    "a": "Customer Sales Quintile vs Customer Profit Quintile: Create a heatmap or cross-tabulation to explore the relationship between customer sales and profit quintiles.",
                    "b": "Category and Segment Analysis: Create a pivot table showing total Sales and total Profit by Category and Segment. Sort by total profit."
                }
            },

            "iii": {
                "section": "Shipping and Delivery Analysis",
                "subtasks": {
                    "a": "Distribution of Shipping Urgency: Visualize the distribution of orders by Shipping Urgency using a pie chart or bar chart.",
                    "b": "Days to Ship vs Profit: Use a violin plot to explore the distribution of Profit across different Days to Ship categories.",
                    "c": "Shipping Mode and Profitability: Create a grouped bar chart comparing the profitability of different shipping modes.",
                    "d": "Regional Shipping Analysis: Use a pivot table to determine preferred shipping modes across regions and analyze their impact on sales and profit."
                }
            },

            "iv": {
                "section": "Regional Sales and Profitability",
                "subtasks": {
                    "a": "Sales and Profit by Region: Visualize total sales and profit by region or state using a map or bar chart.",
                    "b": "State-wise Profitability: Create a pivot table summarizing profitability of each state. Highlight top and bottom states.",
                    "c": "Correlation between State and Profit: Analyze relationships between states and profitability using label encoding."
                }
            },

            "v": {
                "section": "Discount and Pricing Analysis",
                "subtasks": {
                    "a": "Impact of Discounts on Profitability: Use a scatter plot with a trend line to analyze how different discount levels affect profitability.",
                    "b": "Original Price vs Discounted Price: Create a line plot comparing original and discounted prices across product categories or sub-categories."
                }
            },

            "vi": {
                "section": "Temporal Analysis",
                "subtasks": {
                    "a": "Sales and Profit Trends Over Time: Use a time-series plot to analyze sales and profit trends over years or months.",
                    "b": "Order Frequency by Month: Use a bar chart or line plot to show monthly order frequency.",
                    "c": "Yearly Growth in Sales and Profit: Create a year-over-year growth chart to compare sales and profit growth."
                }
            }
        }
    }
}