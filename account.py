from phe import paillier

class Account:
    def __init__(self, account_id, initial_balance, public_key):
        self.account_id = account_id
        self.encrypted_balance = public_key.encrypt(initial_balance)

    def deposit(self, amount, public_key):
        encrypted_amount = public_key.encrypt(amount)
        self.encrypted_balance += encrypted_amount
        return f"Deposited {amount} to Account {self.account_id}."

    def withdraw(self, amount, public_key):
        encrypted_amount = public_key.encrypt(amount)
        self.encrypted_balance -= encrypted_amount
        return f"Withdrew {amount} from Account {self.account_id}."

    def transfer(self, target_account, amount, public_key):
        encrypted_amount = public_key.encrypt(amount)
        self.encrypted_balance -= encrypted_amount
        target_account.encrypted_balance += encrypted_amount
        return f"Transferred {amount} from Account {self.account_id} to Account {target_account.account_id}."

    def get_balance(self, private_key):
        decrypted_balance = private_key.decrypt(self.encrypted_balance)
        encrypted_balance = self.encrypted_balance.ciphertext()  # Encrypted form as a string
        return decrypted_balance, encrypted_balance
