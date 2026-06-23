import pandas as pd
import numpy as np
import joblib
import os
from datetime import datetime

class TrafficPredictor:
    def __init__(self):
        self.model = None
        self.scaler = None
        self.label_encoders = None
        self.target_le = None
        self.load_models()

    def load_models(self):
        if os.path.exists('model.joblib'):
            self.model = joblib.load('model.joblib')
            self.scaler = joblib.load('scaler.joblib')
            self.label_encoders = joblib.load('label_encoders.joblib')
            self.target_le = joblib.load('target_le.joblib')
            
    def predict(self, event_data):
        if not self.model:
            self.load_models()
        if not self.model:
            return {"error": "Model not trained yet. Run train_model.py first."}

        # Format input data
        start_dt = datetime.strptime(event_data['start_datetime'], '%Y-%m-%d %H:%M:%S')
        end_dt = datetime.strptime(event_data['end_datetime'], '%Y-%m-%d %H:%M:%S')
        duration_hours = (end_dt - start_dt).total_seconds() / 3600.0
        
        df = pd.DataFrame([{
            'event_type': event_data['event_type'],
            'event_cause': event_data['event_cause'],
            'requires_road_closure': event_data['requires_road_closure'],
            'corridor': event_data['corridor'],
            'zone': event_data['zone'],
            'junction': event_data['junction'],
            'duration_hours': duration_hours,
            'start_hour': start_dt.hour,
            'start_dayofweek': start_dt.weekday(),
            'is_weekend': 1 if start_dt.weekday() >= 5 else 0
        }])
        
        # Encode categorical
        for col, le in self.label_encoders.items():
            if col in df.columns:
                # Handle unseen labels by assigning to unknown or most frequent (here we fallback to first class for simplicity)
                df[col] = df[col].apply(lambda x: x if x in le.classes_ else le.classes_[0])
                df[col] = le.transform(df[col].astype(str))
                
        # Scale
        X_scaled = self.scaler.transform(df)
        
        # Predict
        pred_encoded = self.model.predict(X_scaled)[0]
        pred_prob = np.max(self.model.predict_proba(X_scaled)[0])
        
        priority = self.target_le.inverse_transform([pred_encoded])[0]
        
        # Generate recommendations based on priority and closure
        recommendations = self.generate_recommendations(priority, event_data)
        
        return {
            "risk_level": priority,
            "confidence": f"{pred_prob * 100:.1f}%",
            "recommendations": recommendations
        }
        
    def generate_recommendations(self, priority, event_data):
        closure = event_data.get('requires_road_closure', False)
        
        if priority == 'High' or closure:
            return {
                "action": "Trigger mandatory dynamic multi-tier structural rerouting vectors immediately.",
                "officers": "14 Tactical Units + 2 Fleet Monitors",
                "barricades": "Type-III Variable Barriers at 4 structural nodes",
                "route": f"Divert inbound traffic at {event_data['junction']} toward alternate expressways",
                "recovery": "Approx. 90-115 minutes structural grid clear time"
            }
        elif priority == 'Medium':
            return {
                "action": "Extend cycle times by 30s along peripheral corridors.",
                "officers": "6 Units assigned to local grid intersections",
                "barricades": "Light directional cones along active lanes",
                "route": "Alternate inner-ring urban bypass corridors advised",
                "recovery": "Approx. 45-60 minutes"
            }
        else:
            return {
                "action": "Maintain default signal intervals. Monitor node metrics.",
                "officers": "4 Units deployed",
                "barricades": "Not recommended",
                "route": "Standard arterial flow configuration",
                "recovery": "Approx. 20-30 minutes post-event close"
            }

predictor = TrafficPredictor()
