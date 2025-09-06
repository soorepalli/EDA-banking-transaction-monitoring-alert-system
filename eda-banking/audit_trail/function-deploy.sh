gcloud functions deploy audit_trail \
  --runtime python310 \
  --trigger-topic banking-transactions \
  --entry-point audit_trail \
  --source . \
  --region asia-southeast1