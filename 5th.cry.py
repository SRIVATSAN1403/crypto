from datetime import datetime

trusted_ca = ["Trusted CA", "College CA", "Government CA"]

issuer = input("Enter issuer name: ")
subject = input("Enter subject name: ")
public_key = input("Enter public key: ")
valid_from = input("Enter valid from date YYYY-MM-DD: ")
valid_to = input("Enter valid to date YYYY-MM-DD: ")

today = datetime.now().date()

from_date = datetime.strptime(valid_from, "%Y-%m-%d").date()
to_date = datetime.strptime(valid_to, "%Y-%m-%d").date()

print("\nCertificate Details")
print("Issuer     :", issuer)
print("Subject    :", subject)
print("Public Key :", public_key)
print("Valid From :", valid_from)
print("Valid To   :", valid_to)

if issuer in trusted_ca and from_date <= today <= to_date and public_key != "":
    print("\nResult: Certificate is trusted and valid.")
else:
    print("\nResult: Certificate is not trusted or expired.")
