from flask import Flask, request, render_template
from phe import paillier
from account import Account

app = Flask(__name__)

# Paillier key generation
public_key, private_key = paillier.generate_paillier_keypair()

# Example accounts
accounts = {
    1: Account(1, 1000.00, public_key),
    2: Account(2, 500.00, public_key)
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/create_account', methods=['POST'])
def create_account():
    acc_id = request.form.get('account_id', '').strip()
    initial_balance = request.form.get('initial_balance', '').strip()
    
    if not acc_id or not initial_balance:
        return render_template('index.html', error="All fields are required.")
    
    try:
        acc_id = int(acc_id)
        initial_balance = float(initial_balance)
    except ValueError:
        return render_template('index.html', error="Invalid input. Please enter numeric values.")
    
    if acc_id in accounts:
        return render_template('index.html', error="Account ID already exists.")
    
    accounts[acc_id] = Account(acc_id, initial_balance, public_key)
    return render_template('index.html', 
                           message=f'Account {acc_id} created successfully with initial balance of {initial_balance}.',
                           encrypted_message=f'Encrypted balance: {public_key.encrypt(initial_balance).ciphertext()}')

@app.route('/deposit', methods=['POST'])
def deposit():
    acc_id = request.form.get('account_id', '').strip()
    amount = request.form.get('amount', '').strip()
    
    if not acc_id or not amount:
        return render_template('index.html', error="All fields are required.")
    
    try:
        acc_id = int(acc_id)
        amount = float(amount)
    except ValueError:
        return render_template('index.html', error="Invalid input. Please enter numeric values.")
    
    if acc_id not in accounts:
        return render_template('index.html', error="Invalid account ID.")
    
    message = accounts[acc_id].deposit(amount, public_key)
    encrypted_amount = public_key.encrypt(amount).ciphertext()
    return render_template('index.html', message=message, encrypted_message=f'Encrypted deposit: {encrypted_amount}')

@app.route('/withdraw', methods=['POST'])
def withdraw():
    acc_id = request.form.get('account_id', '').strip()
    amount = request.form.get('amount', '').strip()
    
    if not acc_id or not amount:
        return render_template('index.html', error="All fields are required.")
    
    try:
        acc_id = int(acc_id)
        amount = float(amount)
    except ValueError:
        return render_template('index.html', error="Invalid input. Please enter numeric values.")
    
    if acc_id not in accounts:
        return render_template('index.html', error="Invalid account ID.")
    
    message = accounts[acc_id].withdraw(amount, public_key)
    encrypted_amount = public_key.encrypt(amount).ciphertext()
    return render_template('index.html', message=message, encrypted_message=f'Encrypted withdrawal: {encrypted_amount}')

@app.route('/transfer', methods=['POST'])
def transfer():
    source_id = request.form.get('source_id', '').strip()
    target_id = request.form.get('target_id', '').strip()
    amount = request.form.get('amount', '').strip()
    
    if not source_id or not target_id or not amount:
        return render_template('index.html', error="All fields are required.")
    
    try:
        source_id = int(source_id)
        target_id = int(target_id)
        amount = float(amount)
    except ValueError:
        return render_template('index.html', error="Invalid input. Please enter numeric values.")
    
    if source_id not in accounts or target_id not in accounts:
        return render_template('index.html', error="Invalid account IDs.")
    
    message = accounts[source_id].transfer(accounts[target_id], amount, public_key)
    encrypted_amount = public_key.encrypt(amount).ciphertext()
    return render_template('index.html', message=message, encrypted_message=f'Encrypted transfer: {encrypted_amount}')

@app.route('/check_balance', methods=['POST'])
def check_balance():
    acc_id = request.form.get('account_id', '').strip()
    
    if not acc_id:
        return render_template('index.html', error="Account ID is required.")
    
    try:
        acc_id = int(acc_id)
    except ValueError:
        return render_template('index.html', error="Invalid input. Please enter a numeric value.")
    
    if acc_id not in accounts:
        return render_template('index.html', error="Invalid account ID.")
    
    decrypted_balance, encrypted_balance = accounts[acc_id].get_balance(private_key)
    return render_template('index.html', 
                           message=f'Decrypted balance for Account {acc_id}: {decrypted_balance}', 
                           encrypted_message=f'Encrypted balance: {encrypted_balance}')

if __name__ == "__main__":
    app.run(debug=True)
