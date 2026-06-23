import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_astram_events(num_records=1500, output_file='astram_events.xlsx'):
    event_types = ['Stadium Concert', 'Marathon / Run', 'Political Rally', 'Major Construction']
    event_causes = ['Massive Attendance', 'Road Interruption', 'Severe Weather Intersection']
    statuses = ['Planned', 'Active', 'Completed']
    priorities = ['Low', 'Medium', 'High']
    corridors = ['Eastern Express Bypass', 'Grand Avenue Hub', 'Northern Ring', 'Southern Artery']
    zones = ['Zone Alpha (Downtown)', 'Zone Beta (Financial District)', 'Zone Gamma (Waterfront)']
    junctions = ['5th & Main St', 'Grand Avenue Hub', 'Central Park West', 'Market & 1st', 'Port Entry']
    
    data = []
    
    # Base location
    base_lat = 40.7128
    base_lon = -74.0060

    start_date = datetime(2026, 1, 1)

    for i in range(num_records):
        e_type = random.choice(event_types)
        e_cause = random.choice(event_causes)
        
        # Latitude and longitude around base
        lat = base_lat + random.uniform(-0.05, 0.05)
        lon = base_lon + random.uniform(-0.05, 0.05)
        
        # Datetimes
        start_dt = start_date + timedelta(days=random.randint(0, 365), hours=random.randint(0, 23), minutes=random.randint(0, 59))
        duration_hours = random.randint(2, 48)
        end_dt = start_dt + timedelta(hours=duration_hours)
        
        req_closure = random.choice([True, False])
        
        # Logic to make data slightly correlated for ML model
        priority = 'Low'
        if req_closure or e_type in ['Stadium Concert', 'Political Rally']:
            priority = random.choice(['Medium', 'High'])
        if e_cause == 'Severe Weather Intersection' and req_closure:
            priority = 'High'
        if e_type == 'Major Construction' and duration_hours > 24:
            priority = random.choice(['Medium', 'High'])

        status = random.choice(statuses)
        corridor = random.choice(corridors)
        zone = random.choice(zones)
        junction = random.choice(junctions)
        desc = f"{e_type} causing {e_cause} at {junction}"
        
        data.append({
            'event_type': e_type,
            'event_cause': e_cause,
            'latitude': lat,
            'longitude': lon,
            'start_datetime': start_dt.strftime('%Y-%m-%d %H:%M:%S'),
            'end_datetime': end_dt.strftime('%Y-%m-%d %H:%M:%S'),
            'requires_road_closure': req_closure,
            'status': status,
            'priority': priority,
            'corridor': corridor,
            'zone': zone,
            'junction': junction,
            'description': desc
        })

    df = pd.DataFrame(data)
    df.to_excel(output_file, index=False)
    print(f"Generated {num_records} records and saved to {output_file}")

if __name__ == "__main__":
    generate_astram_events()
