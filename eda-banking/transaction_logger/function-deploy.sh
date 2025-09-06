gcloud functions deploy log_transaction \
  --runtime python310 \
  --trigger-topic banking-transactions \
  --entry-point log_transaction \
  --source . \
  --region asia-southeast1