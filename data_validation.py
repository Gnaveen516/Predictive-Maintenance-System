import pandas as pd
import numpy as np
from typing import Tuple, Dict, List

class DataValidator:
    """Automated data validation pipeline to ensure data integrity before model training"""
    
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.validation_report = {}
    
    def validate_all(self) -> Tuple[bool, Dict]:
        """Run all validation checks"""
        checks = [
            self.check_missing_values(),
            self.check_target_column(),
            self.check_data_types(),
            self.check_duplicates(),
            self.check_outliers(),
            self.check_class_balance()
        ]
        
        is_valid = all(checks)
        return is_valid, self.validation_report
    
    def check_missing_values(self) -> bool:
        """Check for missing values"""
        missing = self.df.isnull().sum()
        missing_pct = (missing / len(self.df)) * 100
        
        if missing.sum() > 0:
            self.validation_report['missing_values'] = {
                'status': 'warning',
                'details': missing[missing > 0].to_dict(),
                'percentage': missing_pct[missing_pct > 0].to_dict()
            }
            return False
        
        self.validation_report['missing_values'] = {'status': 'passed'}
        return True
    
    def check_target_column(self) -> bool:
        """Validate target column exists and has valid values"""
        if 'Target' not in self.df.columns:
            self.validation_report['target_column'] = {
                'status': 'failed',
                'message': 'Target column not found'
            }
            return False
        
        unique_values = self.df['Target'].unique()
        if not set(unique_values).issubset({0, 1}):
            self.validation_report['target_column'] = {
                'status': 'failed',
                'message': f'Invalid target values: {unique_values}'
            }
            return False
        
        self.validation_report['target_column'] = {'status': 'passed'}
        return True
    
    def check_data_types(self) -> bool:
        """Validate data types are numeric"""
        non_numeric = []
        for col in self.df.columns:
            if col != 'Target' and not pd.api.types.is_numeric_dtype(self.df[col]):
                non_numeric.append(col)
        
        if non_numeric:
            self.validation_report['data_types'] = {
                'status': 'warning',
                'non_numeric_columns': non_numeric
            }
            return False
        
        self.validation_report['data_types'] = {'status': 'passed'}
        return True
    
    def check_duplicates(self) -> bool:
        """Check for duplicate rows"""
        duplicates = self.df.duplicated().sum()
        
        if duplicates > 0:
            self.validation_report['duplicates'] = {
                'status': 'warning',
                'count': int(duplicates),
                'percentage': round((duplicates / len(self.df)) * 100, 2)
            }
            return True  # Not critical
        
        self.validation_report['duplicates'] = {'status': 'passed'}
        return True
    
    def check_outliers(self) -> bool:
        """Detect outliers using IQR method"""
        outlier_columns = {}
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        numeric_cols = [col for col in numeric_cols if col != 'Target']
        
        for col in numeric_cols:
            Q1 = self.df[col].quantile(0.25)
            Q3 = self.df[col].quantile(0.75)
            IQR = Q3 - Q1
            outliers = ((self.df[col] < (Q1 - 1.5 * IQR)) | (self.df[col] > (Q3 + 1.5 * IQR))).sum()
            
            if outliers > 0:
                outlier_columns[col] = {
                    'count': int(outliers),
                    'percentage': round((outliers / len(self.df)) * 100, 2)
                }
        
        if outlier_columns:
            self.validation_report['outliers'] = {
                'status': 'warning',
                'details': outlier_columns
            }
        else:
            self.validation_report['outliers'] = {'status': 'passed'}
        
        return True  # Not critical
    
    def check_class_balance(self) -> bool:
        """Check target class distribution"""
        if 'Target' not in self.df.columns:
            return False
        
        class_dist = self.df['Target'].value_counts()
        class_pct = (class_dist / len(self.df)) * 100
        
        imbalance_ratio = class_dist.max() / class_dist.min() if class_dist.min() > 0 else float('inf')
        
        self.validation_report['class_balance'] = {
            'status': 'warning' if imbalance_ratio > 3 else 'passed',
            'distribution': class_dist.to_dict(),
            'percentage': class_pct.to_dict(),
            'imbalance_ratio': round(imbalance_ratio, 2)
        }
        
        return True
    
    def clean_data(self) -> pd.DataFrame:
        """Clean data based on validation results"""
        df_clean = self.df.copy()
        
        # Remove duplicates
        df_clean = df_clean.drop_duplicates()
        
        # Handle missing values (drop rows with missing values)
        df_clean = df_clean.dropna()
        
        return df_clean
