
# Named constants
MONTHS_PER_YEAR = 12
PERCENT = 100

# Input and validation
while (monthly_investment := float(input(
        "Enter monthly investment: "))) <= 0:
    print("Error: Investment must be positive.")

while (yearly_interest_rate := float(input(
        "Enter yearly interest rate (%): "))) <= 0:
    print("Error: Interest rate must be positive.")

while (investment_years := int(input(
        "Enter investment years: "))) <= 0:
    print("Error: Investment years must be positive.")

# Process
monthly_rate = yearly_interest_rate / PERCENT / MONTHS_PER_YEAR
total_months = investment_years * MONTHS_PER_YEAR
balance = 0

print("\nMonth\tInterest\tBalance")
print("--------------------------------------")

# Calculate monthly compound investment
for month in range(1, total_months + 1):
    balance = balance + monthly_investment
    monthly_revenue = balance * monthly_rate
    balance = balance + monthly_revenue

    print(f"{month}\t${monthly_revenue:.2f}\t\t${balance:,.2f}")

# Calculate total investment revenue
total_invested = monthly_investment * total_months
total_revenue = balance - total_invested

# Output
print(f"\nTotal invested: ${total_invested:,.2f}")
print(f"Total investment value: ${balance:,.2f}")
print(f"Total investment revenue: ${total_revenue:,.2f}")
