import functions_framework
from google.cloud import pubsub_v1
import os
import json

publisher = pubsub_v1.PublisherClient()
#project_id = os.environ["GOOGLE_CLOUD_PROJECT"]
project_id = "cloud-practice-417601"
topic_path = publisher.topic_path(project_id, "banking-transactions")
#topic_path = publisher.topic_path(os.environ["GCP_PROJECT"], "banking-transactions")

@functions_framework.http
def transaction_event(request):
    data = request.get_json(silent=True)
    if not data:
        return {"error": "Invalid request"}, 400

    publisher.publish(topic_path, json.dumps(data).encode("utf-8"))
    return {"message": "Transaction event published"}, 200
