from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, 
    f1_score, confusion_matrix, classification_report,
    roc_auc_score, roc_curve
)
import numpy as np
from typing import Dict, Any

class ModelEvaluator:
    """Comprehensive model evaluation with multiple metrics"""
    
    @staticmethod
    def evaluate_model(y_true, y_pred, y_pred_proba=None) -> Dict[str, Any]:
        """
        Evaluate model performance with comprehensive metrics
        
        Args:
            y_true: True labels
            y_pred: Predicted labels
            y_pred_proba: Predicted probabilities (optional)
        
        Returns:
            Dictionary containing all evaluation metrics
        """
        metrics = {}
        
        # Basic metrics
        metrics['accuracy'] = float(accuracy_score(y_true, y_pred))
        metrics['precision'] = float(precision_score(y_true, y_pred, zero_division=0))
        metrics['recall'] = float(recall_score(y_true, y_pred, zero_division=0))
        metrics['f1_score'] = float(f1_score(y_true, y_pred, zero_division=0))
        
        # Confusion matrix
        cm = confusion_matrix(y_true, y_pred)
        metrics['confusion_matrix'] = {
            'true_negative': int(cm[0][0]),
            'false_positive': int(cm[0][1]),
            'false_negative': int(cm[1][0]),
            'true_positive': int(cm[1][1])
        }
        
        # ROC AUC if probabilities provided
        if y_pred_proba is not None:
            try:
                metrics['roc_auc'] = float(roc_auc_score(y_true, y_pred_proba))
            except:
                metrics['roc_auc'] = None
        
        # Classification report
        report = classification_report(y_true, y_pred, output_dict=True, zero_division=0)
        metrics['classification_report'] = report
        
        # Additional metrics
        metrics['specificity'] = ModelEvaluator._calculate_specificity(cm)
        metrics['false_positive_rate'] = ModelEvaluator._calculate_fpr(cm)
        
        return metrics
    
    @staticmethod
    def _calculate_specificity(cm) -> float:
        """Calculate specificity (True Negative Rate)"""
        tn, fp = cm[0][0], cm[0][1]
        if (tn + fp) == 0:
            return 0.0
        return float(tn / (tn + fp))
    
    @staticmethod
    def _calculate_fpr(cm) -> float:
        """Calculate False Positive Rate"""
        tn, fp = cm[0][0], cm[0][1]
        if (tn + fp) == 0:
            return 0.0
        return float(fp / (fp + tn))
    
    @staticmethod
    def get_metrics_summary(metrics: Dict) -> str:
        """Generate human-readable metrics summary"""
        summary = f"""
Model Performance Summary:
========================
Accuracy:  {metrics['accuracy']:.4f}
Precision: {metrics['precision']:.4f}
Recall:    {metrics['recall']:.4f}
F1-Score:  {metrics['f1_score']:.4f}
{'ROC-AUC:  ' + f"{metrics['roc_auc']:.4f}" if metrics.get('roc_auc') else ''}

Confusion Matrix:
  TN: {metrics['confusion_matrix']['true_negative']}  FP: {metrics['confusion_matrix']['false_positive']}
  FN: {metrics['confusion_matrix']['false_negative']}  TP: {metrics['confusion_matrix']['true_positive']}
"""
        return summary
