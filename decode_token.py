import jwt

secret_key = "k31db9VMzP40pjA8M0OHIbfY0yRR0smXE8GqsV6wAE9CWn7XU56zd1ySA70IT2u2c/d0oRYw4XmUDOzAoToMBA=="
token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1c2VySUQiOiIxIiwicm9sZSI6ImRldiIsImV4cGlyeSI6MTc3MzI1MTk3OSwiaWF0IjoxNzczMjU1OTc5LCJuYW1lIjoibmF0YWxpbyJ9.q0bBkc-8o-DusakxQcErDYQIF_jojlXTzfdd3JIq_38"

import base64
secret_bytes = base64.b64decode(secret_key)

try:
    decoded = jwt.decode(token, secret_bytes, algorithms=["HS256"], options={"verify_exp": False})
    print("✅ Valid:", decoded)
except jwt.InvalidTokenError as e:
    print("❌ Invalid:", e)