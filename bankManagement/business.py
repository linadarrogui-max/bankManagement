try:
    from .models import BankAccount
except ImportError:
    from models import BankAccount


class Bank:
    def __init__(self):
        self.accounts: list[BankAccount] = []

    def search(self, rib: int) -> BankAccount:
        for account in self.accounts:
            if account.rib == rib:
                return account
        raise LookupError("Compte bancaire introuvable.")

    def create(self, account: BankAccount) -> None:
        if not isinstance(account, BankAccount):
            raise TypeError("Le compte doit etre une instance de BankAccount.")
        if any(item.rib == account.rib for item in self.accounts):
            raise ValueError("Ce RIB existe deja.")
        self.accounts.append(account)

    def list(self) -> list[BankAccount]:
        return list(self.accounts)

    def deposit(self, rib: int, amount: float) -> None:
        self.search(rib).deposit(amount)

    def withdraw(self, rib: int, amount: float) -> None:
        self.search(rib).withdraw(amount)

    def transfer(
        self,
        account: BankAccount,
        other: BankAccount,
        amount: float,
    ) -> None:
        account.transfer(amount, other)

    def delete(self, rib: int) -> None:
        account = self.search(rib)
        self.accounts.remove(account)

    def receipt(self, rib: int) -> list[dict]:
        return list(self.search(rib).transactions)

