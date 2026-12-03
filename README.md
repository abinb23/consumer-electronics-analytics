# Consumer Electronics Analytics

## Project Overview

This project analyses consumer electronics purchase behaviour and customer satisfaction using Snowflake, SQL, Python and Streamlit.

The main objective is to explore product categories, brands, customer demographics, product prices, purchase frequency, customer satisfaction and purchase intent.

## Technologies Used

- **Snowflake:** Cloud data storage and data analysis
- **SQL:** Data exploration and analytical queries
- **Python:** Data analysis using a Jupyter notebook
- **Pandas:** Data manipulation
- **Streamlit:** Interactive analytics dashboard
- **GitHub:** Project code and documentation

## Dataset

**Dataset:** Predict Consumer Electronics Sales Dataset  
**Source:** Kaggle  
**Author:** Rabie El Kharoua

The dataset contains 9,000 records and 9 columns:

- ProductID
- ProductCategory
- ProductBrand
- ProductPrice
- CustomerAge
- CustomerGender
- PurchaseFrequency
- CustomerSatisfaction
- PurchaseIntent

The dataset is synthetically generated and is used for educational analysis.

## Project Workflow

1. Downloaded the dataset from Kaggle.
2. Imported the CSV dataset into Snowflake.
3. Created the database, schema and raw data table.
4. Explored the dataset using SQL queries.
5. Prepared the cleaned dataset for analysis.
6. Analysed the data using Python and Pandas.
7. Developed an interactive Streamlit dashboard.
8. Uploaded project files and screenshots to GitHub.

## Snowflake Database

- **Database:** RETAIL_SALES_DB
- **Schema:** ANALYTICS
- **Raw Table:** RAW_ELECTRONICS_DATA
- **Cleaned Table:** CLEAN_ELECTRONICS_DATA

## Dashboard Features

The interactive dashboard includes:

- Total customer records
- Average product price
- Average customer satisfaction
- Purchase intent percentage
- Customer records by product category
- Customer records by product brand
- Average satisfaction by category
- Purchase intent by category
- Product category and brand filters
- Filtered dataset preview

## Key Results

Based on the full dataset:

- Total records: 9,000
- Average product price: 1,527.43
- Average customer satisfaction: 3.00 out of 5
- Overall purchase intent: 56.64%

These results describe the dataset and do not represent verified real-world sales transactions.

## Project Files

- `01_Electronics_Retail_Project_Setup.sql` – Database setup
- `02_Data_Exploration.sql` – SQL analysis queries
- `03_Electronics_Analysis_Notebook.ipynb` – Python analysis notebook
- `streamlit_app.py` – Interactive dashboard application
- `images/` – Project screenshots

## Conclusion

This project demonstrates how cloud data warehousing, SQL, Python and interactive visualisation can be combined to analyse consumer electronics purchase behaviour and customer satisfaction.

## Author

**Abin Benno**

Master's in Business Analytics & Data Science  
EU Business School, Munich

## GitHub Repository

https://github.com/abinb23/consumer-electronics-analytics
