try:
    from .business import Bank
    from .models import ChekingAccount, SavingAccount
except ImportError:
    from business import Bank
    from models import ChekingAccount, SavingAccount


def read_float(label: str) -> float:
    while True:
        try:
            return float(input(label))
        except ValueError:
            print("Veuillez saisir un montant numerique.")


def read_int(label: str) -> int:
    while True:
        try:
            return int(input(label))
        except ValueError:
            print("Veuillez saisir un nombre entier.")


def display_accounts(bank: Bank) -> None:
    accounts = bank.list()
    if not accounts:
        print("Aucun compte bancaire.")
        return

    for account in accounts:
        print(
            f"{account.rib} | {type(account).__name__} | "
            f"{account.email} | Solde: {account.balance:.2f} DH"
        )


def create_account(bank: Bank) -> None:
    email = input("Email: ").strip()
    balance = read_float("Solde initial: ")
    print("1. Compte courant")
    print("2. Compte epargne")
    choice = input("Type de compte: ").strip()

    account = (
        SavingAccount(balance=balance, email=email)
        if choice == "2"
        else ChekingAccount(balance=balance, email=email)
    )
    bank.create(account)
    print(f"Compte cree. RIB: {account.rib}")


def main() -> None:
    bank = Bank()

    while True:
        print("\n=== Gestion Bancaire ===")
        print("1. Creer un compte")
        print("2. Afficher les comptes")
        print("3. Depositer")
        print("4. Retirer")
        print("5. Transferer")
        print("6. Afficher le releve")
        print("7. Supprimer un compte")
        print("0. Quitter")

        choice = input("Votre choix: ").strip()
        try:
            if choice == "1":
                create_account(bank)
            elif choice == "2":
                display_accounts(bank)
            elif choice == "3":
                rib = read_int("RIB: ")
                bank.deposit(rib, read_float("Montant: "))
                print("Depot effectue.")
            elif choice == "4":
                rib = read_int("RIB: ")
                bank.withdraw(rib, read_float("Montant: "))
                print("Retrait effectue.")
            elif choice == "5":
                source = bank.search(read_int("RIB source: "))
                target = bank.search(read_int("RIB destinataire: "))
                bank.transfer(source, target, read_float("Montant: "))
                print("Virement effectue.")
            elif choice == "6":
                rib = read_int("RIB: ")
                account = bank.search(rib)
                print(
                    f"Releve du compte {account.rib} "
                    f"- solde: {account.balance:.2f} DH"
                )
                transactions = bank.receipt(rib)
                if not transactions:
                    print("Aucune transaction.")
                for transaction in transactions:
                    print(transaction)
            elif choice == "7":
                bank.delete(read_int("RIB: "))
                print("Compte supprime.")
            elif choice == "0":
                print("Au revoir.")
                break
            else:
                print("Choix invalide.")
        except (LookupError, TypeError, ValueError) as error:
            print(f"Erreur: {error}")


if __name__ == "__main__":
    main()
    