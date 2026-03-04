"""
Test script to verify all system components
Run this after installation to ensure everything is working
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    try:
        import fastapi
        import pandas
        import sklearn
        import mlflow
        import joblib
        import sqlalchemy
        import pymysql
        from passlib.context import CryptContext
        from jose import jwt
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_config():
    """Test configuration file"""
    print("\nTesting configuration...")
    try:
        from config import (
            DATASETS_DIR, MODELS_DIR, MLFLOW_DIR,
            MLFLOW_TRACKING_URI, MLFLOW_EXPERIMENT_NAME
        )
        print(f"✅ Config loaded successfully")
        print(f"   - Datasets: {DATASETS_DIR}")
        print(f"   - Models: {MODELS_DIR}")
        print(f"   - MLflow: {MLFLOW_DIR}")
        return True
    except Exception as e:
        print(f"❌ Config error: {e}")
        return False

def test_directories():
    """Test if required directories exist"""
    print("\nTesting directories...")
    try:
        from config import DATASETS_DIR, MODELS_DIR, MLFLOW_DIR
        
        dirs = {
            "Datasets": DATASETS_DIR,
            "Models": MODELS_DIR,
            "MLflow": MLFLOW_DIR
        }
        
        all_exist = True
        for name, path in dirs.items():
            if path.exists():
                print(f"✅ {name} directory exists: {path}")
            else:
                print(f"❌ {name} directory missing: {path}")
                all_exist = False
        
        return all_exist
    except Exception as e:
        print(f"❌ Directory test error: {e}")
        return False

def test_modules():
    """Test custom modules"""
    print("\nTesting custom modules...")
    try:
        from data_validation import DataValidator
        from feature_engineering import FeatureEngineer
        from model_evaluation import ModelEvaluator
        print("✅ All custom modules loaded successfully")
        return True
    except Exception as e:
        print(f"❌ Module error: {e}")
        return False

def test_data_validation():
    """Test data validation with sample data"""
    print("\nTesting data validation...")
    try:
        import pandas as pd
        from data_validation import DataValidator
        
        # Create sample data
        sample_data = pd.DataFrame({
            'Feature1': [1, 2, 3, 4, 5],
            'Feature2': [10, 20, 30, 40, 50],
            'Target': [0, 0, 1, 1, 0]
        })
        
        validator = DataValidator(sample_data)
        is_valid, report = validator.validate_all()
        
        print(f"✅ Data validation working")
        print(f"   - Validation status: {'Passed' if is_valid else 'Has warnings'}")
        print(f"   - Checks performed: {len(report)}")
        return True
    except Exception as e:
        print(f"❌ Data validation error: {e}")
        return False

def test_feature_engineering():
    """Test feature engineering"""
    print("\nTesting feature engineering...")
    try:
        import pandas as pd
        from feature_engineering import FeatureEngineer
        
        # Create sample data
        sample_data = pd.DataFrame({
            'Feature1': [1, 2, 3, 4, 5],
            'Feature2': [10, 20, 30, 40, 50]
        })
        
        engineer = FeatureEngineer()
        engineered = engineer.create_features(sample_data)
        scaled = engineer.fit_transform(engineered)
        
        print(f"✅ Feature engineering working")
        print(f"   - Original features: {len(sample_data.columns)}")
        print(f"   - Engineered features: {len(engineered.columns)}")
        return True
    except Exception as e:
        print(f"❌ Feature engineering error: {e}")
        return False

def test_model_evaluation():
    """Test model evaluation"""
    print("\nTesting model evaluation...")
    try:
        import numpy as np
        from model_evaluation import ModelEvaluator
        
        # Create sample predictions
        y_true = np.array([0, 0, 1, 1, 0, 1, 1, 0])
        y_pred = np.array([0, 0, 1, 1, 0, 1, 0, 0])
        y_pred_proba = np.array([0.1, 0.2, 0.8, 0.9, 0.3, 0.85, 0.4, 0.15])
        
        evaluator = ModelEvaluator()
        metrics = evaluator.evaluate_model(y_true, y_pred, y_pred_proba)
        
        print(f"✅ Model evaluation working")
        print(f"   - Accuracy: {metrics['accuracy']:.4f}")
        print(f"   - Precision: {metrics['precision']:.4f}")
        print(f"   - Recall: {metrics['recall']:.4f}")
        print(f"   - F1-Score: {metrics['f1_score']:.4f}")
        return True
    except Exception as e:
        print(f"❌ Model evaluation error: {e}")
        return False

def test_mlflow():
    """Test MLflow setup"""
    print("\nTesting MLflow...")
    try:
        import mlflow
        from config import MLFLOW_TRACKING_URI, MLFLOW_EXPERIMENT_NAME
        
        mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)
        mlflow.set_experiment(MLFLOW_EXPERIMENT_NAME)
        
        print(f"✅ MLflow configured successfully")
        print(f"   - Tracking URI: {MLFLOW_TRACKING_URI}")
        print(f"   - Experiment: {MLFLOW_EXPERIMENT_NAME}")
        return True
    except Exception as e:
        print(f"❌ MLflow error: {e}")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("PREDICTIVE MAINTENANCE SYSTEM - COMPONENT TEST")
    print("="*60)
    
    tests = [
        ("Package Imports", test_imports),
        ("Configuration", test_config),
        ("Directories", test_directories),
        ("Custom Modules", test_modules),
        ("Data Validation", test_data_validation),
        ("Feature Engineering", test_feature_engineering),
        ("Model Evaluation", test_model_evaluation),
        ("MLflow Setup", test_mlflow)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print("="*60)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! System is ready to use.")
        print("\nNext steps:")
        print("1. Start the server: uvicorn backend:app --reload")
        print("2. Open browser: http://localhost:8000/docs")
        print("3. Train a model using the API")
        print("4. View MLflow: mlflow ui")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above.")
        print("Run: pip install -r requirements.txt")
    
    print("="*60)

if __name__ == "__main__":
    main()
