# loan.py

from Bank.account import create_account

def apply_loan(name):
    create_account(name)
    print("Loan application submitted")


if __name__ == "__main__":
    print("Testing loan.py")
    apply_loan("Akash")