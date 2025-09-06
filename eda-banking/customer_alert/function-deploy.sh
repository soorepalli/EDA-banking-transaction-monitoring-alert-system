gcloud functions deploy alert_customer \
  --runtime python310 \
  --trigger-topic banking-transactions \
  --entry-point alert_customer \
  --source . \
  --region asia-southeast1