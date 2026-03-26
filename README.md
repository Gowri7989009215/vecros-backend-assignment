# 🚀 Vecros Backend Assignment – Drone Inspection System

## 📌 Overview

This project is a backend service for managing **Warehouse, Drones, Inspections, and Images**.

It provides REST APIs to:

* Create inspections
* Retrieve inspections (by warehouse & drone)
* Generate upload URLs
* Store image metadata
* Fetch images

---

## 🧠 Architecture

```
Client (Postman)
      ↓
Flask (Local Server)
      ↓
Mock Database (Simulating DynamoDB)
      ↓
Mock S3 URLs (Simulating AWS S3)
```

👉 The system is designed in a way that it can be **easily deployed to AWS (Lambda + DynamoDB + S3)** with minimal changes.

---

## ⚙️ Tech Stack

* Python (Flask)
* REST APIs
* Postman (Testing)
* AWS Services (Design Level)

  * DynamoDB (Simulated)
  * S3 (Simulated)

---

## 📦 Features

### 1. Create Inspection

* Creates a new inspection for a warehouse and drone

### 2. Get Inspections by Warehouse

* Retrieves all inspections under a warehouse

### 3. Get Inspections by Drone

* Retrieves inspections assigned to a drone

### 4. Generate Upload URL

* Generates a **pre-signed upload URL (simulated)**

### 5. Save Image Metadata

* Stores uploaded image reference

### 6. Get Images

* Retrieves all images for an inspection

---

## 🗄️ Database Design (DynamoDB Style)

Single-table design:

| PK            | SK            | Description             |
| ------------- | ------------- | ----------------------- |
| WAREHOUSE#ID  | INSPECTION#ID | Warehouse → Inspections |
| DRONE#ID      | INSPECTION#ID | Drone → Inspections     |
| INSPECTION#ID | IMAGE#ID      | Inspection → Images     |

👉 This design ensures **scalability and fast queries**

---

## 🔌 API Endpoints

### ✅ Create Inspection

POST `/inspection`

```json
{
  "warehouse_id": "W1",
  "drone_id": "D1"
}
```

---

### ✅ Get Inspections by Warehouse

GET `/warehouse/{warehouse_id}/inspections`

---

### ✅ Generate Upload URL

POST `/inspection/{inspection_id}/upload-url`

---

### ✅ Save Image

POST `/inspection/image`

```json
{
  "inspection_id": "ID",
  "image_key": "KEY"
}
```

---

### ✅ Get Images

GET `/inspection/{inspection_id}/images`

---

## ▶️ How to Run Locally

```bash
pip install -r requirements.txt
python app.py
```

Server runs at:

```
http://127.0.0.1:5000
```

---

## 🧪 Testing

All APIs are tested using **Postman**:

* Create → Fetch → Upload URL → Save → Get Images
* Verified all responses and flows

---

## ⚠️ Note on AWS

* DynamoDB and S3 are **simulated locally** for quick development
* The same code structure supports real AWS integration
* Can be deployed using:

  * AWS Lambda
  * API Gateway
  * DynamoDB
  * S3 (Pre-signed URLs)
  * IAM roles

👉 Only minimal configuration changes required

---

## 🔧 AWS Implementation Note

This project is implemented locally using Flask for faster development and testing.

- DynamoDB is simulated using in-memory/mock storage
- S3 pre-signed URLs are simulated
- APIs are tested using Postman

The architecture is designed to be AWS-ready and can be easily migrated to:

- AWS Lambda (for compute)
- API Gateway (for routing)
- DynamoDB (for storage)
- S3 (for image upload)

Only minimal configuration changes are required for deployment.

IAM roles would be used in production (no credentials stored in code).

## 🚀 Key Highlights

* Clean modular backend architecture
* Scalable DynamoDB design (single-table)
* Proper REST API structure
* Error handling and validation
* AWS-compatible implementation

---

## 🏁 Conclusion

This project demonstrates:

* Backend API design
* Database modeling
* AWS architecture understanding
* End-to-end workflow implementation

---

👨‍💻 Developed as part of Vecros Backend Assessment
