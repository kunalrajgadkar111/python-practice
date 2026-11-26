# # # # 1. Problem Statement
# # # # A college requires a Python-based program to maintain basic student information. You are appointed as a Python developer and must develop a program that accepts student details, stores them in appropriate variables, performs basic calculations, and displays a formatted student report.

# # # # Your task is to develop this application using Python.
# # # # 2. Functional Requirements
# # # # Your program must perform the following operations:
# # # # 1. Accept the student's full name.
# # # # 2. Accept the student's age.
# # # # 3. Accept the student's roll number.
# # # # 4. Accept marks obtained in three subjects:
# # # #    - Python Programming
# # # #    - Database Management Systems
# # # #    - Computer Networks
# # # # 5. Calculate the total marks.
# # # # 6. Calculate the average marks.
# # # # 7. Determine whether the student has passed or failed.
# # # # Passing criteria: The student must score at least 40 marks in each subject.

# # # # 8. Display all student information in a properly formatted report.


# # # a = input("Enter student's full name: ")
# # # b = int(input("Enter student's age: "))
# # # c = input("Enter student's roll number: ")
# # # d = int(input("Enter marks obtained in Python Programming: "))
# # # e = int(input("Enter marks obtained in Database Management Systems: "))
# # # f = int(input("Enter marks obtained in Computer Networks: "))   

# # # total_marks = d + e + f
# # # average_marks = total_marks / 3

# # # if d >= 40 and e >= 40 and f >= 40:
# # #     result = "Passed"
# # # else:
# # #     result = "Failed"

# # # print("\nStudent Report:")
# # # print("Name:", a)
# # # print("Age:", b)
# # # print("Roll Number:", c)
# # # print("Python Programming:", d)
# # # print("Database Management Systems:", e)
# # # print("Computer Networks:", f)
# # # print("Total Marks:", total_marks)
# # # print("Average Marks:", average_marks)
# # # print(f"Average Marks: {average_marks:.2f}")
# # # print("Result:", result)



# # # # 2. Problem Statement
# # # # A software company wants to develop an Employee Salary Management System using Python.

# # # # As a Python developer, you are required to create a program that accepts employee details, calculates annual salary, determines bonus eligibility, and displays the employee's final salary information.
# # # # 2. Functional Requirements
# # # # Your program must perform the following operations:
# # # # 1. Accept the employee's full name.
# # # # 2. Accept the employee ID.
# # # # 3. Accept the employee's department.
# # # # 4. Accept the employee's monthly basic salary.
# # # # 5. Accept the employee's years of experience.
# # # # 6. Calculate the annual basic salary.
# # # # 7. Calculate the bonus based on the following company policy.
# # # # Bonus policy:
# # # # Years of experience	Bonus percentage
# # # # Less than 1 year	0%
# # # # 1–2 years	5%
# # # # 3–5 years	10%
# # # # 6–9 years	15%
# # # # 10 years or more	20%

# # # # 8. Calculate the bonus amount.
# # # # 9. Calculate the final annual salary (annual basic salary + bonus).
# # # # 10. Display a properly formatted employee salary report.



# # # employee_name = input("Enter employee's full name: ")
# # # employee_id = input("Enter employee ID: ")  
# # # employee_department = input("Enter employee's department: ")
# # # employee_monthly_salary = float(input("Enter employee's monthly basic salary: "))
# # # employee_years_of_experience = int(input("Enter employee's years of experience: ")) 

# # # #calculate annual basic salary
# # # annual_basic_salary = employee_monthly_salary * 12

# # # if employee_years_of_experience < 1:
# # #     bonus_percentage = 0
# # # elif 1 <= employee_years_of_experience <= 2:
# # #     bonus_percentage = 5
# # # elif 3 <= employee_years_of_experience <= 5:
# # #     bonus_percentage = 10
# # # elif 6 <= employee_years_of_experience <= 9:
# # #     bonus_percentage = 15
# # # else:
# # #     bonus_percentage = 20

# # # bonus_amount = (bonus_percentage / 100) * annual_basic_salary
# # # final_annual_salary = annual_basic_salary + bonus_amount

# # # print("\nEmployee Salary Report:")
# # # print("Name:", employee_name)
# # # print("ID:", employee_id)
# # # print("Department:", employee_department)
# # # print("Monthly Basic Salary:", employee_monthly_salary)
# # # print("Years of Experience:", employee_years_of_experience)
# # # print("Annual Basic Salary:", annual_basic_salary)
# # # print("Bonus Percentage:", bonus_percentage)
# # # print("Bonus Amount:", bonus_amount)
# # # print("Final Annual Salary:", final_annual_salary)


# # # Topic: Electricity Bill Management System

# # # You will develop a program that calculates electricity bills based on consumption slabs.

# # consumer_id = input("Enter consumer ID:")
# # consumer_name = input("Enter consumer name:")
# # units_consumed = float(input("Enter units consumed:"))
# # electricity_rate = 0
# # if units_consumed <= 100:
# #     electricity_rate = units_consumed * 3

# # elif units_consumed <= 200:
# #     electricity_rate = (100 * 3) + ((units_consumed - 100) * 5)

# # elif units_consumed <= 300:
# #     electricity_rate = (100 * 3) + (100 * 5) + ((units_consumed - 200) * 7)

# # else:
# #     electricity_rate = (100 * 3) + (100 * 5) + (100 * 7) + ((units_consumed - 300) * 9)

# # print(f"Electricity Bill: ₹{electricity_rate:.2f}")

# # print("\n========== ELECTRICITY BILL ==========")

# # print(f"Consumer ID: {consumer_id}")
# # print(f"Consumer Name: {consumer_name}")
# # print(f"Units Consumed: {units_consumed}")

# # print("--------------------------------------")

# # print(f"Electricity Charges: ₹{electricity_rate:.2f}")

# # print("======================================")
# # print(f"TOTAL AMOUNT PAYABLE: ₹{electricity_rate:.2f}")
# # print("Thank you for using our services!")

    

# customer_name = input("Enter customer name: ")
# customer_mobile_number = input("Enter customer mobile number: ")
# customer_address = input("Enter customer address: ")
# product_name = input("Enter product name: ")
# product_quantity = int(input("Enter product quantity: "))
# rates = float(input("Enter shopcloths rate per unit: "))
 
 
# if rates <= 1000:
#     discount = (rates * (0/100)) 
# elif rates <= 3000:
#     discount = (rates * (5/100))
# elif rates <= 5000:
#     discount = (rates * (10/100))
# else:
#     discount = (rates * (15/100))

# rate = rates - discount

# #--- delivery charges ---
# delivery_charges = 0
# if rate < 2000:
#     delivery_charges = 0
# elif rate <= 2000:
#     delivery_charges = 50


# print(f"discount :{discount:.2f}")
# print(f"Rate after discount: ₹{rate:.2f}")
# print(f"Delivery Charges: ₹{delivery_charges:.2f}")

# print("\n========== SHOPCLOTHS BILL ==========")
# print(f"Customer Name: {customer_name}")
# print(f"Mobile Number: {customer_mobile_number}")
# print(f"Address: {customer_address}")
# print(f"Rate per Unit: ₹{rates:.2f}")
# print(f"Discount: ₹{discount:.2f}")
# print(f"Final Rate: ₹{rate:.2f}")
# print(f"Delivery Charges: ₹{delivery_charges:.2f}")



# # 1. Problem Statement
# # An e-commerce company wants to develop an Online Shopping Billing System using Python.

# # You are appointed as a Python developer. Your responsibility is to develop a program that calculates customers' shopping bills based on product purchases, discount eligibility and delivery charges.
# # 2. Business Requirements
# # The company follows these policies:

# # A. Shopping discounts
# # Total shopping amount	Discount
# # Below ₹1,000	0%
# # ₹1,000–₹2,999	5%
# # ₹3,000–₹4,999	10%
# # ₹5,000 and above	15%

# # B. Delivery charges
# # Shopping amount	Delivery charge
# # Below ₹2,000	₹50
# # ₹2,000 and above	Free delivery

# # 3. Your responsibilities
# # Develop a Python program that:
# # 1. Collects customer information.
# # 2. Accepts product purchase details.
# # 3. Calculates the total shopping amount.
# # 4. Determines the applicable discount.
# # 5. Calculates the discount amount.
# # 6. Calculates the amount after discount.
# # 7. Determines delivery charges.
# # 8. Calculates the final payable amount.
# # 9. Displays a professional shopping invoice.

# customer_name = input("Enter customer name: ")
# customer_mobile_number = input("Enter customer mobile number: ")    
# customer_address = input("Enter customer address: ")    
# customer_email = input("Enter customer email: ")
# product_name = input("Enter product name: ")
# product_quantity = int(input("Enter product quantity: "))
# rates = float(input("Enter shopcloths rate per unit: "))    


# # -- calculate total shopping amount
# if rates < 1000:
#     discount = (rates * (0/100))    
# elif rates <= 2999:
#     discount = (rates * (5/100))
# elif rates <= 4999:
#     discount = (rates * (10/100))
# else:
#     discount = (rates * (15/100))   
    

# amount_after_discount = rates - discount            
    

# delivery_charges = 0
# if amount_after_discount < 2000:
#     delivery_charges = 50



# final_payable_amount = amount_after_discount + delivery_charges


# if rates < 1000:    
#     discount_percentage = 0
    
        
        
# print("----SHOPPING INVOICE----")
# print(f"Customer Name: {customer_name}")
# print(f"Mobile Number: {customer_mobile_number}")
# print(f"Address: {customer_address}")
# print(f"Email: {customer_email}")
# print(f"Product Name: {product_name}")
# print(f"Product Quantity: {product_quantity}")
# print(f"Rate per Unit: ₹{rates:.2f}")
# print(f"Discount: ₹{discount:.2f}")
# print(f"Amount after Discount: ₹{amount_after_discount:.2f}")
# print(f"Delivery Charges: ₹{delivery_charges:.2f}")
# print(f"Final Payable Amount: ₹{final_payable_amount:.2f}")
# print("------------------------")        




# 1. Problem statement
# A bank wants to develop a basic account management application using Python.

# You are appointed as a Python developer. Your responsibility is to create a program that collects customer information, manages deposits and withdrawals, calculates account balances and determines whether a transaction can be processed.
# 2. Functional requirements
# Your program must:
# 1. Accept customer account number.
# 2. Accept customer full name.
# 3. Accept account type (Savings or Current).
# 4. Accept opening account balance.
# 5. Ask the customer to select a transaction:
#    - Deposit
#    - Withdraw
#    - Check balance
# 6. Accept the transaction amount wherever required.
# 7. Calculate the updated account balance.
# 8. Prevent withdrawals exceeding the available balance.
# 9. Prevent negative or zero transaction amounts.
# 10. Display a formatted bank transaction receipt.
# 3. Business rules
# Condition	Bank policy
# Minimum opening balance	₹1,000
# Minimum deposit	₹100
# Minimum withdrawal	₹100
# Withdrawal exceeding balance	Not allowed
# Zero or negative transaction	Not allowed

customer_account_number = input("Enter customer account number: ")
customer_full_name = input("Enter customer full name: ")
account_type = input("Enter account type (Savings or Current): ")
opening_balance = float(input("Enter opening account balance: "))

transaction_type = input("Select a transaction (Deposit, Withdraw, Check balance): ")

if transaction_type.lower() == "deposit":
    deposit_amount = float(input("Enter deposit amount: "))
    if deposit_amount <= 0:
        print("Deposit amount must be greater than zero.")
    else:
        updated_balance = opening_balance + deposit_amount
        print(f"Deposit successful. Updated balance: ₹{updated_balance:.2f}")
        
elif transaction_type.lower() == "withdraw":
    withdraw_amount = float(input("Enter withdrawal amount: "))
    if withdraw_amount <= 0:
        print("Withdrawal amount must be greater than zero.")
    elif withdraw_amount > opening_balance:
        print("Withdrawal amount exceeds available balance.")
    else:
        updated_balance = opening_balance - withdraw_amount
        print(f"Withdrawal successful. Updated balance: ₹{updated_balance:.2f}")
        
elif transaction_type.lower() == "check balance":
    print(f"Current balance: ₹{opening_balance:.2f}")   
    

print("\n========== BANK TRANSACTION RECEIPT ==========")
print(f"Account Number: {customer_account_number}")
print(f"Customer Name: {customer_full_name}")
print(f"Account Type: {account_type}")
print(f"Opening Balance: ₹{opening_balance:.2f}")
print(f"Transaction Type: {transaction_type}")
        