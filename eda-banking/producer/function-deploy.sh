gcloud functions deploy transaction_event \
  --runtime python310 \
  --trigger-http \
  --entry-point transaction_event \
  --allow-unauthenticated \
  --region asia-southeast1 \
  --source .
