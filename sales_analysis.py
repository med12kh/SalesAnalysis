import numpy as np

# Sales matrix: rows = days, columns = products
sales = np.array([
    [2000, 30, 25],
    [400, 100, 450],
    [150, 5000, 100]
])

#Total sales per day (sum along rows)
total_sales_day = sales.sum(axis=1)
print("Total sales per day:", total_sales_day)
print('-' * 100)

#Total sales per product (sum along columns)
total_sales_product = sales.sum(axis=0)
print("Total sales per product:", total_sales_product)
print('-' * 100)

#Best day (day with highest total sales)
best_day_index = np.argmax(total_sales_day)
print("Best day index:", best_day_index)
print('-' * 100)

#Best product (product with highest total sales)
best_product_index = np.argmax(total_sales_product)
print("Best product index:", best_product_index)
print('-' * 100)

#total sales
total_sales = np.sum(sales)
print("Total sales overall:", total_sales)
print('-' * 100)

#Worst day (day with lowest total sales)
lowest_day_index = np.argmin(total_sales_day)
print("Worst day index:", lowest_day_index)
print('-' * 100)

#Indices of products with total sales > 500
high_sales_products = total_sales_product > 500
high_sales_product_indices = np.where(high_sales_products)[0]
print("Indices of products with total sales > 500:", high_sales_product_indices)