import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data/book_sales.csv")

# Display basic information about the dataset
print("\nDataset Shape:", df.shape)
print("\nTotal Books:", len(df))
print("\nColumns:", df.columns.tolist())

# Display the first 5 rows of the dataset
print("\nFirst 5 Rows:\n", df.head())

#Display the last 5 rows of the dataset
print("\nLast 5 Rows:\n", df.tail())    

#Dataset information 
print("\nDataset Info:\n", df.info())

#Statistical summary of the dataset
print("\nStatistical Summary:\n", df.describe())

#Check missing values
print("\nMissing Values:\n", df.isnull().sum().sum())

#Check duplicated records
print("\nDuplicated Records:\n", df.duplicated().sum().sum())

# Convert date column
df["Sales_Date"] = pd.to_datetime(df["Sales_Date"])

# Check unique genres
print("\nBook Genres:")
print(df["Genre"].unique())

# Count books in each genre
print("\nGenre Distribution:")
print(df["Genre"].value_counts())

# Revenue Distribution Histogram
plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="Revenue",
    bins=10,
    kde=True,
    color="skyblue"
)

plt.title("Distribution of Book Revenue")
plt.xlabel("Revenue (₹)")
plt.ylabel("Number of Books")

plt.savefig("plots/revenue_distribution.png")

plt.show()

# Top 10 Best-Selling Books
top_books = df.nlargest(10, "Units_Sold")

print("\nTop 10 Best-Selling Books:")
print(top_books[["Book_Title", "Units_Sold"]])

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_books,
    x="Units_Sold",
    y="Book_Title",
    hue="Genre",
    palette="viridis"
)

plt.title("Top 10 Best-Selling Books")
plt.xlabel("Units Sold")
plt.ylabel("Book Title")

plt.tight_layout()
plt.savefig("plots/top_10_best_selling_books.png")
plt.show()

# Revenue by Genre
genre_revenue = (
    df.groupby("Genre")["Revenue"]
    .sum()
    .reset_index()
)

genre_revenue = genre_revenue.sort_values(
    by="Revenue",
    ascending=False
)

print("\nRevenue by Genre:")
print(genre_revenue)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=genre_revenue,
    x="Genre",
    y="Revenue",
    hue="Genre",
    palette="magma",
    legend=False
)

plt.title("Total Revenue by Book Genre")
plt.xlabel("Book Genre")
plt.ylabel("Total Revenue (₹)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("plots/revenue_by_genre.png")
plt.show()
plt.close()

plt.figure(figsize=(12, 6))

sns.boxplot(
    data=df,
    x="Genre",
    y="Rating",
    hue="Genre",
    palette="coolwarm",
    legend=False
)

plt.title("Book Ratings Distribution by Genre")
plt.xlabel("Book Genre")
plt.ylabel("Customer Rating")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("plots/ratings_by_genre.png")
plt.show()
plt.close()

# Monthly Sales Analysis
df["Month"] = df["Sales_Date"].dt.month_name()

monthly_sales = (
    df.groupby("Month")["Revenue"]
    .sum()
    .reset_index()
)

print("\nMonthly Sales:")
print(monthly_sales)

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly_sales,
    x="Month",
    y="Revenue",
    marker="o",
    color="blue",
    linewidth=2
)

plt.title("Monthly Book Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Total Revenue (₹)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("plots/monthly_sales_trend.png")
plt.show()
plt.close()

# Calculate Revenue
df["Revenue"] = df["Price"] * df["Units_Sold"]

print("\nCalculated Revenue:")
print(df[["Book_Title", "Price", "Units_Sold", "Revenue"]].head())

# Calculate Total Revenue
total_revenue = df["Revenue"].sum()

print("\nTotal Revenue: ₹", total_revenue)

# Average Book Price
print("Average Book Price:", df["Price"].mean())

# Total Units Sold
print("Total Units Sold:", df["Units_Sold"].sum())

# Average Rating
print("Average Rating:", df["Rating"].mean())

# Highest Revenue Book
best_book = df.loc[df["Revenue"].idxmax()]

print("\nHighest Revenue Book:")
print(best_book[["Book_Title", "Revenue"]])

