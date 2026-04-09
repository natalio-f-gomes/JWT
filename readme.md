echo $(openssl rand -base64 64) > secret_key.txt to generate a random base64 key
cat payload.json | base64 >> JWT_token.txt  base64 the payload
cat payload.json | base64 >> JWT_token.txt base64 header
echo -n "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1c2VySUQiOiIxIiwicm9sZSI6ImRldiIsImV4cGlyeSI6IjE3NzMyNTE5NzkiLCJpYXQiOiIxNzczMjU1OTc5IiwibmFtZSI6Im5hdGFsaW8ifQ" \
  | openssl dgst -sha256 -hmac "a-string-secret-at-least-256-bits-long" -binary \
  | openssl base64 \
  | tr '+/' '-_' \
  | tr -d '=\n'

append the output to the 3rd section of the jwt


