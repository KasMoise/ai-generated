import pytest

# ── Source code under test ──────────────────────────────────────────
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner   = owner
        self.balance = balance
        self.transactions = []
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount
        self.transactions.append(('deposit', amount))
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self.transactions.append(('withdraw', amount))
    def get_balance(self):
        return self.balance

# ── Test cases ──────────────────────────────────────────────────────
def test_deposit_positive_amount():
    account = BankAccount("John")
    account.deposit(100)
    assert account.get_balance() == 100

def test_deposit_zero_amount_raises_error():
    account = BankAccount("John")
    with pytest.raises(ValueError):
        account.deposit(0)

def test_deposit_negative_amount_raises_error():
    account = BankAccount("John")
    with pytest.raises(ValueError):
        account.deposit(-100)

def test_withdraw_positive_amount():
    account = BankAccount("John", 200)
    account.withdraw(50)
    assert account.get_balance() == 150

def test_withdraw_zero_amount_raises_error():
    account = BankAccount("John", 200)
    with pytest.raises(ValueError):
        account.withdraw(0)

def test_withdraw_negative_amount_raises_error():
    account = BankAccount("John", 200)
    with pytest.raises(ValueError):
        account.withdraw(-50)

def test_withdraw_more_than_balance_raises_error():
    account = BankAccount("John", 200)
    with pytest.raises(ValueError):
        account.withdraw(300)

def test_balance_query():
    account = BankAccount("John", 100)
    assert account.get_balance() == 100
