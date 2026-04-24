principal_amount =float(input("Enter a principal amount: "))

time_period = int(input("Enter the time period (Years): "))

interest_rate = float(input("Enter the  Interest Rate: "))

compound_int = principal_amount*((1+(interest_rate/100))**time_period)-principal_amount

print(f"the compound interest of amount {principal_amount} after {time_period} years of time over a {interest_rate} % interest rate is {compound_int}")
