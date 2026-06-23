# SmartTraffic Commander AI

A modern, AI-powered traffic planning web application that predicts congestion impact from event data and recommends resource deployment dynamically.

## Folder Structure

```
d:/hackthon Project/
├── venv/                  # Python virtual environment
├── static/
│   └── index.html         # Frontend Dashboard UI
├── main.py                # FastAPI backend server
├── generate_mock_data.py  # Data generator script for synthetic Astram dataset
├── train_model.py         # ML model training pipeline
├── predictor.py           # ML inference logic and recommendation engine
├── requirements.txt       # Dependencies
└── astram_events.xlsx     # Generated mock dataset (after running generator)
```

## Setup Instructions

1. **Prerequisites**: Python 3.9+ installed.
2. **Virtual Environment**: 
   ```bash
   python -m venv venv
   # Activate it:
   # Windows: .\venv\Scripts\activate
   # Mac/Linux: source venv/bin/activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To test the application end-to-end, execute the following commands in order:

1. **Generate Data**: Create the `astram_events.xlsx` synthetic dataset.
   ```bash
   python generate_mock_data.py
   ```
2. **Train the Model**: Run the XGBoost/Random Forest model training and export preprocessors.
   ```bash
   python train_model.py
   ```
3. **Start the Backend**: Start the FastAPI server which also serves the frontend.
   ```bash
   python main.py
   ```
4. **Access the Dashboard**: Open your web browser and navigate to:
   [http://localhost:8000/static/index.html](http://localhost:8000/static/index.html)

## Technologies Used
- Frontend: HTML5, CSS (Glassmorphism), Vanilla JS
- Backend: FastAPI, Uvicorn
- ML: Pandas, Scikit-learn, RandomForestClassifier
