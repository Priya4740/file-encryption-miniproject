from cryptography.fernet import Fernet

# Load secret key
with open("secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

# Read encrypted file
with open("sample.txt.enc", "rb") as file:
    encrypted_data = file.read()

# Decrypt data
decrypted_data = cipher.decrypt(encrypted_data)

# Save decrypted file
with open("decrypted_sample.txt", "wb") as file:
    file.write(decrypted_data)

print("File decrypted successfully!")