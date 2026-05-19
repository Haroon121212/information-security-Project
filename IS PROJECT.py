from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64
# ------------------------------
# Encrypt Function
# ------------------------------
def encrypt_message(message, key):
    cipher = AES.new(key, AES.MODE_CBC)
    message_bytes = message.encode('utf-8')
    encrypted_bytes = cipher.encrypt(pad(message_bytes, AES.block_size))
    encrypted_text = base64.b64encode(encrypted_bytes).decode('utf-8')
    return encrypted_text, cipher.iv
# ------------------------------
# Decrypt Function
# ------------------------------
def decrypt_message(encrypted_text, key, iv):
    encrypted_bytes = base64.b64decode(encrypted_text)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_bytes = unpad(cipher.decrypt(encrypted_bytes), AES.block_size)
    return decrypted_bytes.decode('utf-8')
# ------------------------------
# MAIN PROGRAM (MENU)
# ------------------------------
key = get_random_bytes(16)
stored_encrypted = None
stored_iv = None
while True:
    print("==========================")
    print(" AES ENCRYPTION SYSTEM ")
    print("==========================")
    print("1. Encrypt Message")
    print("2. Decrypt Message")
    print("3. Exit")
    choice = input("Enter choice: ")
    # --------------------------
    # ENCRYPTION
    # --------------------------
    if choice == "1":
        message = input("Enter message: ")
        encrypted_message, iv = encrypt_message(message, key)
        stored_encrypted = encrypted_message
        stored_iv = iv
        print("Encrypted Message:")
        print(encrypted_message)
    # --------------------------
    # DECRYPTION
    # --------------------------
    elif choice == "2":
        if stored_encrypted is None:
            print("No message encrypted yet!")
        else:
            decrypted = decrypt_message(stored_encrypted, key, stored_iv)
            print("Decrypted Message:")
            print(decrypted)
    # --------------------------
    # EXIT
    # --------------------------
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")
        