from cryptography.fernet import Fernet

# Load secret key
with open("secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

# Read original file
with open("sample.txt", "rb") as file:
    file_data = file.read()

# Encrypt data
encrypted_data = cipher.encrypt(file_data)

# Save encrypted file
with open("sample.txt.enc", "wb") as file:
    file.write(encrypted_data)

print("File encrypted successfully!")