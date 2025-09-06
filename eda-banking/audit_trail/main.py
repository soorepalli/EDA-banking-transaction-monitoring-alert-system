import base64
import json
from datetime import datetime

def audit_trail(event, context):
    data = json.loads(base64.b64decode(event['data']).decode('utf-8'))
    data["audit_timestamp"] = datetime.utcnow().isoformat() + "Z"
    print(f"Audit Log for TXN: {data['transaction_id']} at {data['audit_timestamp']}")
