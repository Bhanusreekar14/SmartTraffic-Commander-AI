import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

def preprocess_data(df):
    df['start_datetime'] = pd.to_datetime(df['start_datetime'])
    df['end_datetime'] = pd.to_datetime(df['end_datetime'])
    df['duration_hours'] = (df['end_datetime'] - df['start_datetime']).dt.total_seconds() / 3600.0
    
    df['start_hour'] = df['start_datetime'].dt.hour
    df['start_dayofweek'] = df['start_datetime'].dt.dayofweek
    df['is_weekend'] = df['start_dayofweek'].apply(lambda x: 1 if x >= 5 else 0)
    
    # Drop irrelevant or unprocessable columns
    features = df.drop(columns=['latitude', 'longitude', 'start_datetime', 'end_datetime', 'status', 'description', 'priority'])
    target = df['priority']
    
    return features, target

def train():
    file_path = 'astram_events.xlsx'
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found. Run generate_mock_data.py first.")
        return
        
    df = pd.read_excel(file_path)
    X, y = preprocess_data(df)
    
    # Identify categorical columns
    categorical_cols = ['event_type', 'event_cause', 'requires_road_closure', 'corridor', 'zone', 'junction']
    
    # Encode categorical features
    label_encoders = {}
    for col in categorical_cols:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))
        label_encoders[col] = le
        
    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Encode target
    target_le = LabelEncoder()
    y_encoded = target_le.fit_transform(y)
    
    X_train, X_test, y_train, y_test = train_test_split(X_scaled, y_encoded, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    accuracy = model.score(X_test, y_test)
    print(f"Model trained. Accuracy: {accuracy:.4f}")
    
    # Save artifacts
    joblib.dump(model, 'model.joblib')
    joblib.dump(scaler, 'scaler.joblib')
    joblib.dump(label_encoders, 'label_encoders.joblib')
    joblib.dump(target_le, 'target_le.joblib')
    print("Saved model and preprocessors to disk.")

if __name__ == "__main__":
    train()
