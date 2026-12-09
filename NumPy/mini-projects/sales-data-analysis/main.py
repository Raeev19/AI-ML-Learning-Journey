import numpy as np

sales = np.array([
    [12000, 15000, 18000],
    [14000, 16000, 20000],
    [10000, 17000, 22000],
    [18000, 19000, 25000],
    [16000, 21000, 24000],
    [20000, 22000, 28000]
])

months = np.array([
    "Jan", "Feb", "Mar",
    "Apr", "May", "Jun"
])

products = np.array([
    "Laptop", "Mobile", "Tablet"
])

#Monthly-wise total sales
monthly_total=np.sum(sales,axis=1) 

print("Total sales for each month:",monthly_total,"\n")

#6-months product-wise sales
product_total=np.sum(sales,axis=0)

print("Total sales for each product:",product_total,"\n")

#Highest monthly sales 
maxi=np.max(monthly_total)

print("Highest monthly sales:",maxi)
print("Month with highest sales:", months[np.argmax(monthly_total)],"\n")

#Highest product sales
best_product_index = np.argmax(product_total)

print("Best product:", products[best_product_index])
print("Total sales:", product_total[best_product_index],"\n")

#Average sales of each products
avg=np.mean(sales,axis=0)

print("Average sales of each products",avg)
print("Overall Average of products:",np.mean(avg),"\n")

#Month with lowest total sales
mmin=np.min(monthly_total)

print("Month with lowest total sales:",months[np.argmin(monthly_total)],"\n")

#Product with lowest total sales
pmin=np.min(product_total)

print("Product with lowest total sales:",products[np.argmin(product_total)],"\n")

#Percentage contribuation of each products
Total=np.sum(sales)

print("Percentage contribution of each product to total revenue")

for i in range(0,3,1):
    print(products[i],":",(product_total[i]/Total)*100)
print(" ")    

#Months where total sales exceeds 55000
print("Moths where total sales exceeds 55000")

for i in range(0,6,1):
    if monthly_total[i]>55000:
        print(months[i],":",monthly_total[i])
print(" ")

# Sort products by total sales in descending order
sorted_indices = np.argsort(product_total)[::-1]

print("Products sorted by total sales:")

for i in sorted_indices:
    print(products[i], ":", product_total[i])        
print(" ")

# Highest-selling product in each month
highest_indices = np.argmax(sales, axis=1)

print("Highest-selling product month-wise:")

for i in range(len(months)):
    product_index = highest_indices[i]
    print(
        months[i], ":",
        products[product_index], "-",
        sales[i, product_index]
    )
print(" ")

#Sales range of each products
print("Sales range of each products")

for i in range(len(products)):
    print(products[i], ":", "sales range:", np.max(sales[:, i]), "-", np.min(sales[:, i]))
print(" ")

#Month with the highest total sales growth compared to the previous month    
# Calculate month-wise sales growth
growth = np.diff(monthly_total)
print("Monthly sales growth:", growth,"\n")

# Find the highest growth
max_growth_index = np.argmax(growth)
print("Highest sales growth:",growth[max_growth_index])
print("Month:",months[max_growth_index + 1])
print(" ")

# Calculate percentage growth month-wise
growth = np.diff(monthly_total)

previous_month = monthly_total[:-1]

growth_percentage = (growth / previous_month) * 100
print("Month-wise sales growth percentage:")

for i in range(len(growth_percentage)):
    print(months[i + 1], ":", round(growth_percentage[i], 2), "%")
print(" ")

# Product-wise sales growth
january_sales = sales[0, :]
june_sales = sales[-1, :] 

growth_percentage = (
    (june_sales - january_sales) / january_sales
) * 100

print("Product-wise sales growth:")

for i in range(len(products)):
    print(products[i], ":", round(growth_percentage[i], 2), "%")
print(" ")

# Find standard deviation of each product
std_values = np.std(sales, axis=0)

print("Standard deviation of each product:")
for i in range(len(products)):
    print(products[i], ":", round(std_values[i], 2))

# Find the most consistent product
min_index = np.argmin(std_values)

print("\nMost consistent product:",products[min_index],"\n")

# Calculate Coefficient of Variation (CV)

mean_values = np.mean(sales, axis=0)
std_values = np.std(sales, axis=0)

cv = (std_values / mean_values) * 100

print("Coefficient of Variation:")
for i in range(len(products)):
    print(products[i], ":", round(cv[i], 2), "%")

# Find the most consistent product
min_index = np.argmin(cv)

print("\nMost consistent product:", products[min_index])

# Min-Max Normalization

min_values = np.min(sales, axis=0)
max_values = np.max(sales, axis=0)

normalized_sales = (
    (sales - min_values) /
    (max_values - min_values)
)

print("Normalized Sales Data:")
print(np.round(normalized_sales, 2))

# Correlation between products

correlation = np.corrcoef(sales, rowvar=False)

print("Correlation Matrix:")
print(np.round(correlation, 2))

print("\nProduct names:", products)

# Advanced Boolean Filtering

condition = (sales[:, 0] > 15000) & (sales[:, 2] > 20000)

filtered_sales = sales[condition]
filtered_months = months[condition]

print("Months satisfying both conditions:")

for i in range(len(filtered_months)):
    print(
        filtered_months[i],
        ": Laptop =", filtered_sales[i, 0],
        ", Tablet =", filtered_sales[i, 2]
    )

# Reshaping and Aggregation
# Reshape 2D array into 1D array
flat_sales = sales.reshape(-1)

print("Flattened Sales Data:")
print(flat_sales)

# Aggregation operations
print("\nTotal Sales:", np.sum(flat_sales))
print("Average Sales:", np.mean(flat_sales))
print("Maximum Sales:", np.max(flat_sales))
print("Minimum Sales:", np.min(flat_sales))    

# Final Sales Insights Summary

monthly_total = np.sum(sales, axis=1)
product_total = np.sum(sales, axis=0)

# Overall statistics
total_revenue = np.sum(sales)
average_sales = np.mean(sales)

# Best and worst performing month
best_month = np.argmax(monthly_total)
worst_month = np.argmin(monthly_total)

# Best and worst performing product
best_product = np.argmax(product_total)
worst_product = np.argmin(product_total)

# Product contribution
contribution = (product_total / total_revenue) * 100

# Product-wise standard deviation
std_values = np.std(sales, axis=0)

# Most consistent product
consistent_product = np.argmin(std_values)

# Display report
print("========== SALES ANALYSIS REPORT ==========")

print("Total Revenue:", total_revenue)
print("Average Sales:", round(average_sales, 2))

print("\nBest Month:", months[best_month])
print("Worst Month:", months[worst_month])

print("\nBest Product:", products[best_product])
print("Worst Product:", products[worst_product])

print("\nProduct Contribution:")

for i in range(len(products)):
    print(products[i], ":", round(contribution[i], 2), "%")

print("\nMost Consistent Product:", products[consistent_product])

print("===========================================")
