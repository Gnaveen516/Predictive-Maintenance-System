# API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication Endpoints

### 1. Check Username/Email Availability
**Endpoint:** `GET /check-availability`

**Query Parameters:**
- `username` (optional): Username to check
- `email` (optional): Email to check

**Example:**
```bash
curl "http://localhost:8000/check-availability?username=john123"
```

**Response:**
```json
{
  "exists": false
}
```

### 2. Register User
**Endpoint:** `POST /register`

**Request Body:**
```json
{
  "username": "john123",
  "email": "john@example.com",
  "password": "SecurePass123!"
}
```

**Example:**
```bash
curl -X POST "http://localhost:8000/register" \
  -H "Content-Type: application/json" \
  -d '{"username":"john123","email":"john@example.com","password":"SecurePass123!"}'
```

**Response:**
```json
{
  "message": "User registered successfully",
  "user_id": 1
}
```

### 3. Login (Get Token)
**Endpoint:** `POST /token`

**Request Body (form-urlencoded):**
```
username=john123
password=SecurePass123!
```

**Example:**
```bash
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=john123&password=SecurePass123!"
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 4. Protected Route (Test Authentication)
**Endpoint:** `GET /protected`

**Headers:**
```
Authorization: Bearer <your_token>
```

**Example:**
```bash
curl "http://localhost:8000/protected" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Response:**
```json
{
  "message": "Hello john123, you accessed a protected route!"
}
```

## Machine Learning Endpoints

### 5. Upload Dataset
**Endpoint:** `POST /upload-dataset/`

**Form Data:**
- `machine`: Machine name (e.g., "Lathe Machine")
- `file`: CSV file

**Example:**
```bash
curl -X POST "http://localhost:8000/upload-dataset/" \
  -F "machine=Lathe Machine" \
  -F "file=@lathe_data.csv"
```

**Response:**
```json
{
  "message": "Dataset uploaded for Lathe Machine",
  "path": "c:\\Users\\navee\\OneDrive\\Desktop\\PdM_project\\datasets\\Lathe_Machine.csv"
}
```

### 6. Train Model
**Endpoint:** `POST /train-model/`

**Form Data:**
- `machine`: Machine name

**Example:**
```bash
curl -X POST "http://localhost:8000/train-model/" \
  -F "machine=Lathe Machine"
```

**Response:**
```json
{
  "message": "Model trained for Lathe Machine",
  "mlflow_run_id": "a1b2c3d4e5f6g7h8i9j0",
  "validation_report": {
    "missing_values": {
      "status": "passed"
    },
    "target_column": {
      "status": "passed"
    },
    "data_types": {
      "status": "passed"
    },
    "duplicates": {
      "status": "passed"
    },
    "outliers": {
      "status": "warning",
      "details": {
        "Spindle Speed": {
          "count": 15,
          "percentage": 1.5
        }
      }
    },
    "class_balance": {
      "status": "passed",
      "distribution": {
        "0": 800,
        "1": 200
      },
      "percentage": {
        "0": 80.0,
        "1": 20.0
      },
      "imbalance_ratio": 4.0
    }
  },
  "metrics": {
    "accuracy": 0.9550,
    "precision": 0.9333,
    "recall": 0.9400,
    "f1_score": 0.9366,
    "roc_auc": 0.9725,
    "confusion_matrix": {
      "true_negative": 152,
      "false_positive": 8,
      "false_negative": 6,
      "true_positive": 34
    }
  },
  "model_path": "c:\\Users\\navee\\OneDrive\\Desktop\\PdM_project\\models\\Lathe_Machine_model.pkl"
}
```

### 7. Predict Failure
**Endpoint:** `POST /predict/`

**Request Body:**
```json
{
  "machine": "Lathe Machine",
  "parameters": {
    "Spindle Speed": 1800,
    "Tool Pressure": 5.8,
    "Cutting Temperature": 75,
    "Vibration": 0.8
  }
}
```

**Example:**
```bash
curl -X POST "http://localhost:8000/predict/" \
  -H "Content-Type: application/json" \
  -d '{
    "machine": "Lathe Machine",
    "parameters": {
      "Spindle Speed": 1800,
      "Tool Pressure": 5.8,
      "Cutting Temperature": 75,
      "Vibration": 0.8
    }
  }'
```

**Response:**
```json
{
  "failure_probability": 0.78,
  "alert": "Spindle speed is high. Please conduct maintenance surveys to check for overheating or misalignment. (Value: 1800, Deviation: 25.0% above the allowed range)."
}
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Dataset must contain 'Target' column"
}
```

### 401 Unauthorized
```json
{
  "detail": "Invalid username or password"
}
```

### 404 Not Found
```json
{
  "detail": "Model not trained yet"
}
```

## MLflow Integration

### View Experiments
After training models, view MLflow UI:

```bash
cd PdM_project
mlflow ui
```

Then open: `http://localhost:5000`

### Logged Information
- **Parameters**: n_estimators, test_size, random_state, scaling_method
- **Metrics**: accuracy, precision, recall, f1_score, roc_auc
- **Artifacts**: model files, validation reports, confusion matrices, feature importance

## Data Validation Report Fields

| Field | Description |
|-------|-------------|
| `missing_values` | Checks for null values in dataset |
| `target_column` | Validates Target column exists and has binary values |
| `data_types` | Ensures all features are numeric |
| `duplicates` | Detects duplicate rows |
| `outliers` | IQR-based outlier detection |
| `class_balance` | Analyzes target class distribution |

## Model Evaluation Metrics

| Metric | Description |
|--------|-------------|
| `accuracy` | Overall correctness (TP+TN)/(TP+TN+FP+FN) |
| `precision` | Positive prediction accuracy TP/(TP+FP) |
| `recall` | True positive rate TP/(TP+FN) |
| `f1_score` | Harmonic mean of precision and recall |
| `roc_auc` | Area under ROC curve |
| `specificity` | True negative rate TN/(TN+FP) |
| `confusion_matrix` | TP, TN, FP, FN breakdown |

## Supported Machines

1. Lathe Machine
2. Milling Machine
3. Drill Machine
4. Grinder
5. Injection Molding Machine
6. CNC Router
7. Press Machine
8. 3D Printer
9. Compressor
10. Pump
11. HVAC System
12. Boiler
13. Water Jet Cutter
14. Laser Cutting Machine
15. CNC Milling Machine
16. Extrusion Machine
17. Forklift
18. Heat Exchanger
19. Conveyor System
20. Packaging Machine
21. Robotic Arm
22. Vacuum Forming Machine
23. Hydraulic Press
24. Industrial Oven
25. Food Processing Machine
26. Metal Shearing Machine
27. Injection Stretch Blow Molding Machine
28. Vacuum Pump
29. Centrifugal Fan
30. Cooling Tower
31. Diesel Generator
32. Electrical Transformer
33. Automatic Welding Machine

## Notes

- All timestamps are in UTC
- JWT tokens expire after 30 minutes
- Maximum file upload size: 10MB (configurable)
- Supported file format: CSV only
- Required CSV columns: numeric features + 'Target' column (0 or 1)
