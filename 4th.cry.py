import hashlib
import hmac
import json
import base64
import os
from datetime import datetime, timedelta

used_nonces = set()
secret_key = b"KDC_SECRET_KEY"

username = input("Enter username: ")

ticket_data = {
    "username": username,
    "service": "Exam_Login_Server",
    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "nonce": os.urandom(8).hex()
}

data_string = json.dumps(ticket_data, sort_keys=True)

signature = hmac.new(secret_key, data_string.encode(), hashlib.sha256).hexdigest()

ticket = {
    "data": ticket_data,
    "signature": signature
}

encoded_ticket = base64.b64encode(json.dumps(ticket).encode()).decode()

print("\nTicket Generated:")
print(encoded_ticket)

print("\nValidating Ticket...")

decoded_ticket = json.loads(base64.b64decode(encoded_ticket).decode())

received_data = decoded_ticket["data"]
received_signature = decoded_ticket["signature"]

check_string = json.dumps(received_data, sort_keys=True)
new_signature = hmac.new(secret_key, check_string.encode(), hashlib.sha256).hexdigest()

ticket_time = datetime.strptime(received_data["time"], "%Y-%m-%d %H:%M:%S")
current_time = datetime.now()

if received_signature != new_signature:
    print("Result: Invalid ticket.")
elif current_time - ticket_time > timedelta(minutes=5):
    print("Result: Ticket expired. Replay attack prevented.")
elif received_data["nonce"] in used_nonces:
    print("Result: Replay attack detected.")
else:
    used_nonces.add(received_data["nonce"])
    print("Result: Ticket valid. Login successful.")

print("\nAgain using same ticket:")

if received_data["nonce"] in used_nonces:
    print("Result: Replay attack detected. Same ticket cannot be reused.")
