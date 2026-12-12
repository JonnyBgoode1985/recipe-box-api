from werkzeug.security import generate_password_hash, check_password_hash

password = "not-a-real-password-123"

hash_value = generate_password_hash(password)
print("Hash:", hash_value)

print("Correct password check:",
      check_password_hash(hash_value, "not-a-real-password-123"))

print("Incorrect password check:",
      check_password_hash(hash_value, "wrong-password"))
