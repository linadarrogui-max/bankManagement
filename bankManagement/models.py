from typing import Optional


class BankAccount:
    rib: int = 0

    def __init__(
        self,
        account_number: Optional[int] = None,
        balance: float = 0,
        email: str = "",
    ):
        if balance < 0:
            raise ValueError("Le solde initial ne peut pas etre negatif.")

        BankAccount.rib += 1
        self.account_number = BankAccount.rib
        self.rib = self.account_number
        self.balance = float(balance)
        self.email = email
        self.transactions: list[dict] = []

    def deposit(self, amount: float) -> None:
        amount = self._validate_amount(amount)
        self.balance += amount
        self.transactions.append({"type": "deposit", "amount": amount})

    def withdraw(self, amount: float) -> None:
        amount = self._validate_amount(amount)
        if amount > self.balance:
            raise ValueError("Solde insuffisant.")
        self.balance -= amount
        self.transactions.append({"type": "withdraw", "amount": amount})

    def transfer(
        self,
        amount: float,
        other: Optional["BankAccount"] = None,
    ) -> None:
        if other is None:
            raise ValueError("Le compte destinataire est obligatoire.")
        amount = self._validate_amount(amount)
        if amount > self.balance:
            raise ValueError("Solde insuffisant.")

        self.balance -= amount
        other.balance += amount
        self.transactions.append(
            {"type": "transfer", "amount": amount, "to": other.account_number}
        )
        other.transactions.append(
            {"type": "transfer", "amount": amount, "from": self.account_number}
        )

    @staticmethod
    def _validate_amount(amount: float) -> float:
        if not isinstance(amount, (int, float)):
            raise TypeError("Le montant doit etre numerique.")
        amount = float(amount)
        if amount <= 0:
            raise ValueError("Le montant doit etre positif.")
        return amount


class SavingAccount(BankAccount):
    pass


class ChekingAccount(BankAccount):
    pass
