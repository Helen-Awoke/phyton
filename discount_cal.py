# Function to calculate discount
def calculate_discount(price, discount_percent):
    """
    Takes the original price and discount percentage as parameters.
    If discount is 20% or higher, apply it.
    Otherwise, return the original price.
    """
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price

# Prompt the user for input
original_price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

# Call the function
final_price = calculate_discount(original_price, discount_percent)

# Print results
if discount_percent >= 20:
    print("The final price after applying the discount is:", final_price)
else:
    print("No discount applied. The price remains:", final_price)