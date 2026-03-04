import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler
import joblib
from pathlib import Path
from config import MODELS_DIR

class FeatureEngineer:
    """Feature engineering pipeline for predictive maintenance"""
    
    def __init__(self, scaling_method='standard'):
        self.scaling_method = scaling_method
        self.scaler = StandardScaler() if scaling_method == 'standard' else MinMaxScaler()
        self.feature_names = None
    
    def create_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create engineered features from raw data"""
        df_engineered = df.copy()
        numeric_cols = df_engineered.select_dtypes(include=[np.number]).columns
        numeric_cols = [col for col in numeric_cols if col != 'Target']
        
        # Statistical features
        if len(numeric_cols) >= 2:
            df_engineered['feature_mean'] = df_engineered[numeric_cols].mean(axis=1)
            df_engineered['feature_std'] = df_engineered[numeric_cols].std(axis=1)
            df_engineered['feature_max'] = df_engineered[numeric_cols].max(axis=1)
            df_engineered['feature_min'] = df_engineered[numeric_cols].min(axis=1)
            df_engineered['feature_range'] = df_engineered['feature_max'] - df_engineered['feature_min']
        
        # Interaction features (product of first two features if available)
        if len(numeric_cols) >= 2:
            df_engineered[f'{numeric_cols[0]}_x_{numeric_cols[1]}'] = (
                df_engineered[numeric_cols[0]] * df_engineered[numeric_cols[1]]
            )
        
        return df_engineered
    
    def fit_transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """Fit scaler and transform features"""
        self.feature_names = X.columns.tolist()
        X_scaled = self.scaler.fit_transform(X)
        return pd.DataFrame(X_scaled, columns=self.feature_names, index=X.index)
    
    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """Transform features using fitted scaler"""
        X_scaled = self.scaler.transform(X)
        return pd.DataFrame(X_scaled, columns=self.feature_names, index=X.index)
    
    def save_scaler(self, machine_name: str):
        """Save the fitted scaler"""
        scaler_path = MODELS_DIR / f"{machine_name}_scaler.pkl"
        joblib.dump(self.scaler, scaler_path)
    
    @staticmethod
    def load_scaler(machine_name: str):
        """Load a saved scaler"""
        scaler_path = MODELS_DIR / f"{machine_name}_scaler.pkl"
        if scaler_path.exists():
            return joblib.load(scaler_path)
        return None
    
    def get_feature_importance_summary(self, model, top_n=10):
        """Get feature importance from trained model"""
        if hasattr(model, 'feature_importances_'):
            importance_df = pd.DataFrame({
                'feature': self.feature_names,
                'importance': model.feature_importances_
            }).sort_values('importance', ascending=False).head(top_n)
            return importance_df.to_dict('records')
        return None
