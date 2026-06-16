from Bank.customer import show_customer
from Bank.account import create_account
from Bank.loan import apply_loan

name = input("Enter your name: ")

create_account(name)
show_customer(name)
apply_loan(name)