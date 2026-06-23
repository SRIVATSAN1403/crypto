import hashlib

# Small RSA values for educational purpose
p = 61
q = 53

n = p * q
phi = (p - 1) * (q - 1)

e = 17
d = 2753

message = input("Enter message to sign: ")

message_hash = int(hashlib.sha256(message.encode()).hexdigest(), 16) % n

signature = pow(message_hash, d, n)

print("\nPublic Key  :", (e, n))
print("Private Key :", (d, n))
print("Message Hash:", message_hash)
print("Signature   :", signature)

verify_message = input("\nEnter message to verify: ")

verify_hash = int(hashlib.sha256(verify_message.encode()).hexdigest(), 16) % n

decrypted_hash = pow(signature, e, n)

print("\nVerified Hash:", decrypted_hash)

if verify_hash == decrypted_hash:
    print("Result: Signature verified successfully.")
    print("Authentication and non-repudiation are ensured.")
else:
    print("Result: Signature verification failed.")
    print("Message was changed or signature is invalid.")
