
# Real-Time Banking Fraud Detection Pipeline on Google Cloud

📌 Overview

**🎯 Use Case Title**
**Real-Time Banking Fraud Detection Pipeline on Google Cloud**

This project demonstrates an event-driven fraud detection system built using Google Cloud Platform (GCP) services. The system simulates real-time banking transactions, detects suspicious activity, and triggers alerts using scalable and secure GCP components.

Fraud detection in banking requires low-latency processing, event-driven architecture, and scalable pipelines. This implementation leverages Cloud Run / Cloud Function (HTTP API), Cloud Pub/Sub, BigQuery, Cloud Functions and Cloud logging with Error reporting to achieve real-time fraud detection.

Here is a detailed Blueprint to build a small Event-Driven Architecture (EDA) based application using Google Cloud Platform (GCP), tailored specifically for the Banking Domain. This can be used as a live demo to educate and demonstrate EDA concepts to participants.



## ✅ Objective

Build a secure, event-driven system to process banking transactions, trigger fraud detection, store logs, and send customer alerts using asynchronous event-based communication on GCP.
## Scenario

Whenever a banking transaction occurs (ATM withdrawal, UPI payment, NEFT transfer), an event is published to a Pub/Sub topic.

Then, multiple services respond:

- Fraud Detection Service
- Transaction Logger
- Customer Notification Service
- Audit Event Recorder
## 🧱 GCP Architecture Components

| Component              | GCP Service                            | Purpose                                        |
| ---------------------- | -------------------------------------- | ---------------------------------------------- |
| Event Producer         | Cloud Run / Cloud Function (API)       | Publishes banking transaction events           |
| Event Broker           | Cloud Pub/Sub                          | Decouples producer and consumers               |
| Event Consumers        | Cloud Functions                        | Fraud detection, notifications, logging, audit |
| Storage for Logs/Audit | Firestore / BigQuery / Cloud Storage   | Persist transaction and audit trail            |
| Notification Service   | Twilio (via API) / SendGrid / Firebase | Send SMS/email to customers                    |
| Monitoring & Logging   | Cloud Logging, Cloud Monitoring        | Track flow, errors, and throughput             |
| IAM                    | IAM & Service Accounts                 | Secure service communication and roles         |
    

## 🚀 GCP Services Used

- Pub/Sub – Real-time messaging for transaction ingestion.
- BigQuery – Scalable data warehouse for analytics.
- Cloud Functions – Event-driven fraud alerts.
- Cloud Storage – Store transaction datasets and logs.
- Cloud Monitoring & Logging – Observability for the entire pipeline.
## ✅ Prerequisites Before You Start

1. Google Cloud Project set up
2. Billing enabled
3. Cloud Functions API & Pub/Sub API enabled
4. gcloud CLI installed and authenticated
5. Python 3.9+ and pip installed
## Workflow

![Folder Structure](images/folder-structure.png)
![Workflow](images/workflow.png)
## Example Event PayLoad (json)

```
{
  "transaction_id": "TXN982345",
  "account_id": "ACC100023",
  "amount": 5000.00,
  "type": "ATM_WITHDRAWAL",
  "location": "Hyderabad",
  "timestamp": "2025-07-24T10:25:00Z"
}
```


## Step by Step Implementation plan

1. Create Pub/Sub Topic

```
gcloud pubsub topics create banking-transactions

```
2. Create Subscriptions

```
gcloud pubsub subscriptions create fraud-detection-sub --topic=banking-transactions
gcloud pubsub subscriptions create log-transactions-sub --topic=banking-transactions
gcloud pubsub subscriptions create alert-customer-sub --topic=banking-transactions
gcloud pubsub subscriptions create audit-trail-sub --topic=banking-transactions

```

3. Producer – Cloud Function/API (Cloud Run) - Code file
4. Consumer 1 – Fraud Detection Function - Code file
5. Consumer 2 – Logger Function - Code file
6. Consumer 3 – Alert Notification - Code file
7. Consumer 4 – Audit Trail Recorder
## 🔍 Monitoring and Debugging Tools

- Cloud Logging for each function
- Pub/Sub Metrics for event throughput
- Error Reporting for crash tracking

## Demo

1. Deploy Cloud Function: transaction_event
2. Send test transaction:

```
curl -X POST https://REGION-PROJECT.cloudfunctions.net/transaction_event \
-H "Content-Type: application/json" \
-d '{"transaction_id":"TXN1001","account_id":"ACC001","amount":20000,"type":"NEFT","location":"Mumbai","timestamp":"2025-07-24T12:30:00Z"}'

```

3. Show logs from:

- Fraud Detection
- Alerting System
- Logging DB
- Audit Trail

**Create Producer Function (Publishes to Pub/Sub)**
## Deploy a Function
```
gcloud functions deploy transaction_event \
  --runtime python310 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point transaction_event \
  --source . \
  --region asia-south1
```

**Create Fraud Detection Function**
## Deploy a Function
```
gcloud functions deploy fraud_detection \
  --runtime python310 \
  --trigger-topic banking-transactions \
  --entry-point fraud_detection \
  --source . \
  --region asia-south1

```

**Create Transaction Logger (Firestore)**
```
gcloud firestore databases create --region=<<region-name>

```
## Deploy a function

```
gcloud functions deploy log_transaction \
  --runtime python310 \
  --trigger-topic banking-transactions \
  --entry-point log_transaction \
  --source . \
  --region asia-south1
```

**Create Customer Notification Function**

## Deploy a function
```
gcloud functions deploy alert_customer \
  --runtime python310 \
  --trigger-topic banking-transactions \
  --entry-point alert_customer \
  --source . \
  --region asia-south1
```
## Testing

1. Deploy each function using its function-deploy.sh 
(Check the each folder for function-deploy.sh file)

or Execute the  command to deploy the functions

Example:
```
gcloud functions deploy transaction_event \
  --runtime python310 \
  --trigger-http \
  --entry-point transaction_event \
  --allow-unauthenticated \
  --region asia-south1 \
  --source .
```

*check the functions*
```
gcloud functions list
```

2. Send a test transaction using curl:
```
curl -X POST https://REGION-PROJECT.cloudfunctions.net/transaction_event \
-H "Content-Type: application/json" \
-d '{
  "transaction_id": "TXN12345",
  "account_id": "ACC2025",
  "amount": 25000,
  "type": "ATM_WITHDRAWAL",
  "location": "Hyderabad",
  "timestamp": "2025-07-24T12:30:00Z"
}'
```
*Check the region project name*

### Output
```{ "message": "Transaction event published" }```

3. Observe logs in GCP Console → Logging.
### Monitor Cloud Function Execution (Fraud, Logger, Alert, Audit)
```GCP Console → Cloud Functions → Choose Function → Logs tab```

#### Check the logs (below informaton)
- Received transaction TXN456
- Flagged as fraud
- Stored in Firestore
- Customer alert sent
- Audit log created


## Errors to fix
✅ Fix Existing Function Permissions (Without Re-deploying)
```
gcloud functions add-iam-policy-binding transaction_event \
  --region <<region-name>> \
  --member="allUsers" \
  --role="roles/cloudfunctions.invoker"
```

✅ Fix / Create Firestore Database
```
gcloud firestore databases create --location=<<region-name>
```
## ✅ Final Notes

| Checkpoint           | Where to Verify                           |
| -------------------- | ----------------------------------------- |
| Event received       | Cloud Function logs (`transaction_event`) |
| Pub/Sub delivery     | Pub/Sub > Topic > Subscriptions           |
| Fraud detection      | Logs for `fraud_detector`                 |
| Logging to Firestore | Firestore DB > transactions collection    |
| Alerts sent          | Logs / Notifications / Email              |
| Audit Trail          | Logs, BigQuery or custom storage          |

## Authors

- [@soorepalli](https://github.com/soorepalli)


## 📜 License

[MIT](https://mit-license.org/)

This project is licensed under the MIT License.