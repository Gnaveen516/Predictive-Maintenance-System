# 🔧 Predictive Maintenance System

<img width="960" height="494" alt="image" src="https://github.com/user-attachments/assets/d511fdcb-2d0d-4b3a-9b8e-dcf7c6d0db4b" />


[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green)](https://fastapi.tiangolo.com/)
[![MLflow](https://img.shields.io/badge/MLflow-2.9.2-orange)](https://mlflow.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> ⚠️ **Academic Project**: This is a final-year project demonstrating ML automation and production-ready API development for educational and portfolio purposes.

A comprehensive machine learning-based predictive maintenance system that predicts equipment failures using operational parameters. Built with FastAPI, Random Forest, and MLflow for production-ready deployment.

## 🎯 Project Overview

This system leverages machine learning to predict equipment failures before they occur, enabling proactive maintenance and reducing downtime. The project implements end-to-end automation from data validation to model deployment.

### Key Features

- **Machine Learning**: Random Forest classifier for failure prediction
- **33 Equipment Types**: Pre-trained models for various industrial machines
- **Automated Data Validation**: Comprehensive validation pipeline ensuring data integrity
- **Feature Engineering**: Automated feature creation and scaling
- **MLflow Integration**: Experiment tracking and model versioning
- **REST API**: FastAPI-based endpoints for training and prediction
- **Authentication**: JWT-based secure user authentication
- **Comprehensive Metrics**: Precision, Recall, F1-Score, ROC-AUC, Confusion Matrix

## 🏗️ Architecture

```
├── Data Validation Pipeline
│   ├── Missing value detection
│   ├── Outlier detection
│   ├── Data type validation
│   └── Class balance analysis
│
├── Feature Engineering
│   ├── Statistical features (mean, std, max, min)
│   ├── Interaction features
│   └── Feature scaling (StandardScaler/MinMaxScaler)
│
├── Model Training (MLflow Tracked)
│   ├── Random Forest Classifier
│   ├── Hyperparameter logging
│   └── Model versioning
│
├── Model Evaluation
│   ├── Accuracy, Precision, Recall, F1-Score
│   ├── ROC-AUC Score
│   ├── Confusion Matrix
│   └── Feature Importance
│
└── Prediction API
    ├── Real-time predictions
    ├── Dynamic alert generation
    └── Failure probability calculation
```

## 📋 Supported Equipment

The system supports 33 different types of industrial equipment:

- CNC Machines (Milling, Router, Turning Center)
- Manufacturing Equipment (Injection Molding, Extrusion, Press)
- Power Systems (Diesel Generator, Electrical Transformer, Boiler)
- HVAC Systems (Cooling Tower, Heat Exchanger)
- Material Handling (Forklift, Conveyor, Robotic Arm)
- And 20+ more industrial machines

## 🚀 Installation

### Prerequisites

- Python 3.8+
- MySQL Database
- pip package manager

### Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd PdM_project
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure database**
Update `config.py` with your MySQL credentials:
```python
DATABASE_URL = "mysql+pymysql://user:password@localhost:3306/database"
```

**OR** use environment variables (recommended):
```bash
cp .env.example .env
# Edit .env with your credentials
```

**Generate a secure SECRET_KEY:**
```bash
# Using Python
python -c "import secrets; print(secrets.token_hex(32))"

# Using OpenSSL
openssl rand -hex 32
```

4. **Run the application**
```bash
uvicorn backend:app --reload --host 0.0.0.0 --port 8000
```

## 📊 API Endpoints

### Authentication

#### Register User
```http
POST /register
Content-Type: application/json

{
  "username": "user123",
  "email": "user@example.com",
  "password": "securepass"
}
```

#### Login
```http
POST /token
Content-Type: application/x-www-form-urlencoded

username=user123&password=securepass
```

### Model Training

#### Upload Dataset
```http
POST /upload-dataset/
Content-Type: multipart/form-data

machine: "Lathe Machine"
file: dataset.csv
```

#### Train Model
```http
POST /train-model/
Content-Type: multipart/form-data

machine: "Lathe Machine"
```

**Response:**
```json
{
  "message": "Model trained for Lathe Machine",
  "mlflow_run_id": "abc123...",
  "validation_report": {
    "missing_values": {"status": "passed"},
    "outliers": {"status": "warning", "details": {...}},
    "class_balance": {"status": "passed"}
  },
  "metrics": {
    "accuracy": 0.95,
    "precision": 0.93,
    "recall": 0.94,
    "f1_score": 0.935,
    "roc_auc": 0.97,
    "confusion_matrix": {
      "true_negative": 150,
      "false_positive": 10,
      "false_negative": 8,
      "true_positive": 142
    }
  }
}
```

### Prediction

#### Predict Failure
```http
POST /predict/
Content-Type: application/json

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

**Response:**
```json
{
  "failure_probability": 0.78,
  "alert": "Spindle speed is high. Please conduct maintenance surveys..."
}
```

## 🔬 MLflow Experiment Tracking

All training runs are automatically tracked in MLflow:

```bash
# View MLflow UI
mlflow ui --backend-store-uri file:///path/to/mlruns
```

**Tracked Metrics:**
- Model parameters (n_estimators, test_size, etc.)
- Performance metrics (accuracy, precision, recall, F1, ROC-AUC)
- Validation reports
- Feature importance
- Confusion matrices
- Model artifacts

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Backend Framework** | FastAPI |
| **ML Algorithm** | Random Forest (scikit-learn) |
| **Experiment Tracking** | MLflow |
| **Feature Engineering** | pandas, numpy, scikit-learn |
| **Database** | MySQL + SQLAlchemy |
| **Authentication** | JWT (python-jose) |
| **Password Hashing** | bcrypt (passlib) |
| **Model Serialization** | joblib |

## 📈 Data Validation Pipeline

The automated validation pipeline checks:

1. **Missing Values**: Detects and reports null values
2. **Data Types**: Ensures numeric features
3. **Duplicates**: Identifies duplicate records
4. **Outliers**: IQR-based outlier detection
5. **Class Balance**: Analyzes target distribution
6. **Target Column**: Validates binary classification target

## 🎨 Feature Engineering

Automated feature creation includes:

- **Statistical Features**: mean, std, max, min, range
- **Interaction Features**: Cross-products of key parameters
- **Feature Scaling**: StandardScaler or MinMaxScaler
- **Feature Importance**: Tracked for model interpretability

## 📊 Model Evaluation Metrics

Comprehensive evaluation includes:

- **Accuracy**: Overall correctness
- **Precision**: Positive prediction accuracy
- **Recall**: True positive detection rate
- **F1-Score**: Harmonic mean of precision and recall
- **ROC-AUC**: Area under ROC curve
- **Specificity**: True negative rate
- **Confusion Matrix**: Detailed classification breakdown

## 🔐 Security Features

- JWT-based authentication
- Password hashing with bcrypt
- Protected endpoints
- Token expiration (30 minutes)
- Email and username uniqueness validation
- Environment variable configuration for sensitive data

**See [SECURITY.md](SECURITY.md) for detailed security practices.**

## 📁 Project Structure

```
PdM_project/
├── backend.py              # Main FastAPI application
├── config.py               # Configuration management
├── data_validation.py      # Automated validation pipeline
├── feature_engineering.py  # Feature engineering module
├── model_evaluation.py     # Comprehensive metrics
├── crud.py                 # Database operations
├── database.py             # Database configuration
├── models.py               # SQLAlchemy models
├── schemas.py              # Pydantic schemas
├── requirements.txt        # Python dependencies
├── datasets/               # Training datasets
├── models/                 # Trained models & scalers
└── mlruns/                 # MLflow experiment tracking
```

## 🎯 Use Cases

1. **Manufacturing**: Predict CNC machine failures
2. **Power Generation**: Monitor diesel generators and transformers
3. **HVAC Systems**: Prevent cooling system breakdowns
4. **Material Handling**: Optimize forklift and conveyor maintenance
5. **Industrial Processing**: Monitor pumps, compressors, and boilers

## 📝 Dataset Format

Training datasets should be CSV files with:
- Numeric feature columns (operational parameters)
- `Target` column with binary values (0: Normal, 1: Failure)

Example:
```csv
Spindle Speed,Tool Pressure,Cutting Temperature,Vibration,Target
1500,5.2,65,0.6,0
1900,5.9,78,0.9,1
```

## 🚦 Getting Started

1. **Register an account** via `/register` endpoint
2. **Login** to get JWT token
3. **Upload dataset** for your equipment type
4. **Train model** - system will validate data, engineer features, and track with MLflow
5. **Make predictions** using operational parameters

## 📊 Performance Benchmarks

Typical model performance across equipment types:
- **Accuracy**: 92-97%
- **Precision**: 90-95%
- **Recall**: 88-94%
- **F1-Score**: 89-94%
- **ROC-AUC**: 0.94-0.98

## 🤝 Contributing

This is a final-year academic project demonstrating:
- End-to-end ML pipeline development
- Production-ready API design
- Experiment tracking and model versioning
- Automated data validation and feature engineering
- Comprehensive model evaluation

## 👨‍💻 Author

**Naveen**
- Final Year Project: Predictive Maintenance System
- Technologies: Python, FastAPI, Random Forest, MLflow, MySQL
- Focus: ML Automation, MLOps, Production API Development

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 Support

If you find this project useful, please consider giving it a ⭐!

---

**Note**: This system demonstrates industry-standard practices for ML model development, deployment, and monitoring in production environments. Developed as an academic project showcasing end-to-end ML automation capabilities.
