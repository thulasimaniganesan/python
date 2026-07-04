# # print("thulasi-data-engg");

#  Task 1 use diffrent type of data type variable and print it
# customer_id = 20001;
# customer_name = 'thulasimani';
# product_name = 'Laptop';
# quantity = 1;
# price = 75000;
# order_date = '03-july-2026';

# print ("Transaction Summary");
# print ("----------------------");
# print('Customer:' ,customer_id);
# print('Product:' ,customer_id);
# print('Amount:' ,price);
# print('Status:' ,'Order placed');

# Task 2 print math function value in order value
# price =75000.00;
# quantity =2;
# total_order_amount = price*quantity;

# print (f"Total Order Amount: {total_order_amount}");


#Task 3 print math function value in discount price

price =75000;
quantity =2;
discount_percent = 20;
total_order_amount_before_discount = price*quantity;
total_discount_amount =  ((discount_percent/100)*total_order_amount_before_discount);
total_order_amount = total_order_amount_before_discount - total_discount_amount;

print("Order Summary");
print("--------------------");
print (f"Total Amount: ₹{total_order_amount_before_discount:.2f}");
print (f"Discount ({discount_percent}%): ₹{total_discount_amount:.2f}");
print (f"Final Amount: ₹{total_order_amount:.2f}");


# Task 3 output

# Order Summary
# --------------------
# Total Amount: ₹150000.00
# Discount (20%): ₹30000.00
# Final Amount: ₹120000.00


# Day 1 Progress

# we've now covered:

# Variables
# Data types (basic usage)
# Arithmetic operators
# Input/Output
# f-strings
# Basic business logic
# Production coding style
# Code review practices

