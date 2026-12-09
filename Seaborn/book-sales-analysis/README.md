# Book Sales Analysis Using Seaborn

## Project Overview
This project performs Exploratory Data Analysis (EDA) on a book sales dataset using Python, Pandas, Matplotlib, and Seaborn.

The goal is to analyze book sales, revenue, ratings, and genre performance through statistical analysis and data visualization.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Dataset Information
The dataset contains 100 book records with the following columns:

- Book_ID
- Book_Title
- Author
- Genre
- Price
- Units_Sold
- Rating
- Publication_Year
- Sales_Date
- Revenue

## Revenue Calculation

Revenue is calculated using:

`Revenue = Price × Units_Sold`

## Analysis Performed

1. Dataset exploration and inspection
2. Missing values and duplicate checking
3. Statistical summary
4. Genre distribution
5. Revenue distribution using Histogram
6. Top 10 best-selling books
7. Revenue analysis by genre
8. Ratings distribution by genre
9. Monthly sales revenue trends
10. Business metrics such as total revenue and units sold

## Visualizations

All generated visualizations are saved in the `plots/` directory.

- revenue_distribution.png
- top_10_best_selling_books.png
- revenue_by_genre.png
- ratings_by_genre.png
- monthly_sales_trend.png

## Project Structure

```text
book-sales-analysis/
│
├── data/
│   └── book_sales.csv
│
├── plots/
│   ├── revenue_distribution.png
│   ├── top_10_best_selling_books.png
│   ├── revenue_by_genre.png
│   ├── ratings_by_genre.png
│   └── monthly_sales_trend.png
│
├── main.py
└── README.md
```

## Learning Outcomes

- Learned data exploration using Pandas.
- Practiced data aggregation and grouping.
- Calculated revenue using business metrics.
- Created statistical visualizations using Seaborn.
- Improved understanding of Exploratory Data Analysis (EDA).

## Author
Dev Raj

B.Tech CSE (AI) Student