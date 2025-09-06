import base64
import json

def alert_customer(event, context):
    data = json.loads(base64.b64decode(event['data']).decode('utf-8'))
    message = f"Dear customer, your transaction of ₹{data['amount']} via {data['type']} is successful."
    print(f"[SMS] To {data['account_id']}: {message}")
