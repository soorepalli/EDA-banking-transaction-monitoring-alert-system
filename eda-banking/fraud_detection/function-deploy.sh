gcloud functions deploy fraud_detection \
  --runtime python310 \
  --trigger-topic banking-transactions \
  --entry-point fraud_detection \
  --source . \
  --region asia-southeast1