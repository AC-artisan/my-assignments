import csv 
data_sales = []


# read sales_data.csv using DictReader
with open("sales_data.csv", "r") as file:
    data = csv.DictReader(file)
    for row in data:
        data_sales.append(row)
print(f"{len(data_sales)} individual sales for January have been found.")

print("\n--- Sales Data ---\n")
# calculate revenue per product
prices = {}
for row in data_sales:
    product = row["product"]
    price = float(row["price"])
    quantity = int(row["quantity"])
    revenue = price * quantity

    if product in prices:
        prices[product] += revenue
    else:
        prices[product] = revenue

for product, revenue in prices.items():
    print(f"{product}: ${revenue:.2f}")

# calculate total revenue
total_revenue = sum(prices.values())
print(f"\nTotal Revenue: ${total_revenue:.2f}")

# calculate total quantity sold per product
quantities = {}
for row in data_sales:
    product = row["product"]
    quantity = int(row["quantity"])

    if product in quantities:
        quantities[product] += quantity
    else:
        quantities[product] = quantity

# print total quantity sold per product
print(f"\nTotal Quantity Sold per Product:")
for product, quantity in quantities.items():
    print(f"{product}: {quantity}")

# calculate day with the highest revenue
daily_revenue = {}  
for row in data_sales:
    date = row["date"]
    price = float(row["price"])
    quantity = int(row["quantity"])
    revenue = price * quantity

    if date in daily_revenue:
        daily_revenue[date] += revenue
    else:
        daily_revenue[date] = revenue

# print day with the highest revenue
highest_day = max(daily_revenue, key=daily_revenue.get)
print(f"\nDay with Highest Revenue: {highest_day} (${daily_revenue[highest_day]:.2f})")


# formatted summary to sales_report.txt
with open("sales_report.txt", "w") as file:
    file.write(f"{len(data_sales)} individual sales for January have been found.\n\n")
    file.write("--- Sales Data ---\n\n")
    for product, revenue in prices.items():
        file.write(f"{product}: ${revenue:.2f}\n")
    file.write(f"\nTotal Revenue: ${total_revenue:.2f}\n")
    file.write(f"\nTotal Quantity Sold per Product:\n")
    for product, quantity in quantities.items():
        file.write(f"{product}: {quantity}\n")
    file.write(f"\nDay with Highest Revenue: {highest_day} (${daily_revenue[highest_day]:.2f})\n")

# summary csv: product_summary.csv
with open("product_summary.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Product", "Total Revenue", "Total Quantity Sold"])
    for product in prices:
        writer.writerow([product, f"{prices[product]:.2f}", quantities[product]])
        
