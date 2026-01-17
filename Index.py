# Function to calculate the final price after discount
def calculate_discount(price, discount_percent):
    # Check if the discount is 20% or higher
    if discount_percent >= 20:
        # Calculate discount amount
        discount_amount = (discount_percent / 100) * price
        
        # Calculate final price after discount
        final_price = price - discount_amount
        
        return final_price
    else:
        # Return original price if discount is less than 20%
        return price


# Given values
price = 5000
discount_percent = 25

# Call the function with the given values
final_price = calculate_discount(price, discount_percent)

# Display the result
if final_price < price:
    print(f"Original Price: ₦{price}")
    print(f"Discount Percentage: {discount_percent}%")
    print(f"Final Price after Discount: ₦{final_price}")
else:
    print(f"No discount applied. Price remains: ₦{price}")
