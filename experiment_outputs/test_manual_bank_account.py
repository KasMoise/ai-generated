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
def test_initial_balance():   assert BankAccount("Alice").get_balance() == 0
def test_initial_custom():    assert BankAccount("Bob", 500).get_balance() == 500
def test_deposit():
    acc = BankAccount("C"); acc.deposit(100); assert acc.get_balance() == 100
def test_multi_deposit():
    acc = BankAccount("D"); acc.deposit(100); acc.deposit(50)
    assert acc.get_balance() == 150
def test_withdraw():
    acc = BankAccount("E", 200); acc.withdraw(50); assert acc.get_balance() == 150
def test_overdraft():
    acc = BankAccount("F", 10)
    with pytest.raises(ValueError): acc.withdraw(50)
def test_negative_deposit():
    with pytest.raises(ValueError): BankAccount("G").deposit(-5)
def test_negative_withdraw():
    acc = BankAccount("H", 100)
    with pytest.raises(ValueError): acc.withdraw(-10)
def test_zero_deposit():
    with pytest.raises(ValueError): BankAccount("I").deposit(0)
