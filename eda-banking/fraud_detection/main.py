import base64
import json

def fraud_detection(event, context):
    data = json.loads(base64.b64decode(event['data']).decode('utf-8'))
    amount = data.get("amount", 0)
    if amount > 10000:
        print(f"[ALERT] Fraud Check: Transaction {data['transaction_id']} suspicious (Amount: ₹{amount})")
    else:
        print(f"Transaction {data['transaction_id']} is clean.")
