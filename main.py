from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from predictor import TrafficPredictor
import uvicorn
import pandas as pd
import os

app = FastAPI(title="SmartTraffic Commander AI")

# Mount static files for frontend
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Serve index.html at root
@app.get("/")
async def serve_root():
    return FileResponse("static/index.html", media_type="text/html")

predictor = TrafficPredictor()

class EventData(BaseModel):
    event_type: str
    event_cause: str
    zone: str
    junction: str
    start_time: str
    end_time: str
    requires_road_closure: bool
    
@app.post("/api/predict")
def predict_risk(data: EventData):
    # Dummy date to combine with time for duration calculation
    today = "2026-06-20"
    
    # Simple mapping
    event_dict = {
        'event_type': data.event_type,
        'event_cause': data.event_cause,
        'requires_road_closure': data.requires_road_closure,
        'corridor': "Grand Avenue Hub", # Default or extract
        'zone': data.zone,
        'junction': data.junction,
        'start_datetime': f"{today} {data.start_time}:00",
        'end_datetime': f"{today} {data.end_time}:00"
    }
    
    result = predictor.predict(event_dict)
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
        
    return result

@app.get("/api/dashboard/stats")
def get_stats():
    # Fallback stats
    stats = {
        "total_events": 0,
        "high_risk": 0,
        "hotspot_zones": 0
    }
    try:
        if os.path.exists('astram_events.xlsx'):
            df = pd.read_excel('astram_events.xlsx')
            stats['total_events'] = len(df)
            stats['high_risk'] = int(len(df[df['priority'] == 'High']))
            stats['hotspot_zones'] = int(df['zone'].nunique())
    except Exception as e:
        pass
    
    return stats

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
