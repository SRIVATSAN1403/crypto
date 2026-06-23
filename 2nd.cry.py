import hashlib

file_name = "data.txt"

original_content = input("Enter original file content: ")

with open(file_name, "w") as file:
    file.write(original_content)

with open(file_name, "rb") as file:
    original_hash = hashlib.sha256(file.read()).hexdigest()

print("\nOriginal File Hash:", original_hash)

modified_content = input("Enter modified file content: ")

with open(file_name, "w") as file:
    file.write(modified_content)

with open(file_name, "rb") as file:
    new_hash = hashlib.sha256(file.read()).hexdigest()

print("New File Hash     :", new_hash)

if original_hash == new_hash:
    print("Result: File is safe. No tampering detected.")
else:
    print("Result: File is tampered. Modification detected.")
