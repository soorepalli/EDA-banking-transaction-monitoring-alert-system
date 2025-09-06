import base64
import json
from google.cloud import firestore

def log_transaction(event, context):
    data = json.loads(base64.b64decode(event['data']).decode('utf-8'))
    db = firestore.Client()
    db.collection("transactions").document(data["transaction_id"]).set(data)
    print(f"Logged transaction: {data['transaction_id']}")
