import json
import base64
import hmac
import hashlib

# 1. Setup Data
secret_key = "k31db9VMzP40pjA8M0OHIbfY0yRR0smXE8GqsV6wAE9CWn7XU56zd1ySA70IT2u2c/d0oRYw4XmUDOzAoToMBA=="
header = {"typ": "JWT", "alg": "HS256"}
payload = {"userID": "1", "role": "dev", "expiry": 1773251979, "iat": 1773255979, "name": "natalio"}

def jwt_b64_encode(data_dict):
    json_str = json.dumps(data_dict, separators=(',', ':'))
    return base64.urlsafe_b64encode(json_str.encode('utf-8')).rstrip(b'=')

# 2. Encode Parts
encoded_header = jwt_b64_encode(header)
encoded_payload = jwt_b64_encode(payload)

# 3. Create Signing Input
signing_input = encoded_header + b"." + encoded_payload

# 4. Decode the Base64 secret, then sign
secret_bytes = base64.b64decode(secret_key)  # ← key fix for base64 secrets

signature_bytes = hmac.new(
    secret_bytes,
    signing_input,
    hashlib.sha256
).digest()

# 5. Encode Signature
encoded_signature = base64.urlsafe_b64encode(signature_bytes).rstrip(b'=')

# 6. Final Result
full_jwt = f"{encoded_header.decode()}.{encoded_payload.decode()}.{encoded_signature.decode()}"
print(full_jwt)