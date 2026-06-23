import hashlib
import time

text = input("Enter text: ")
data = text.encode()

start = time.perf_counter()
md5_hash = hashlib.md5(data).hexdigest()
md5_time = time.perf_counter() - start

start = time.perf_counter()
sha_hash = hashlib.sha256(data).hexdigest()
sha_time = time.perf_counter() - start

print("\nMD5 Hash     :", md5_hash)
print("SHA-256 Hash :", sha_hash)
print("MD5 Time     :", md5_time)
print("SHA-256 Time :", sha_time)

print("\nAnalysis:")
print("MD5 is faster but less secure.")
print("SHA-256 is more secure and has better collision resistance.")
