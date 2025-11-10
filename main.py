from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Base, Observation
from schemas import ObservationCreate, ObservationUpdate, ObservationOut
from database import engine, SessionLocal
from weather_service import get_weather_data
from datetime import datetime

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/ingest", response_model=ObservationOut)
def ingest_observation(obs_in: ObservationCreate, db: Session = Depends(get_db)):
    try:
        weather = get_weather_data(obs_in.city, obs_in.country)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    obs = Observation(
        city=weather["city"],
        country=weather["country"],
        latitude=weather["latitude"],
        longitude=weather["longitude"],
        temperature_c=weather["temperature_c"],
        windspeed_kmh=weather["windspeed_kmh"],
        observation_time=weather["observation_time"],
        notes=obs_in.notes
    )
    db.add(obs)
    db.commit()
    db.refresh(obs)
    return obs

@app.get("/observations", response_model=list[ObservationOut])
def get_observations(db: Session = Depends(get_db)):
    return db.query(Observation).all()

@app.get("/observations/{obs_id}", response_model=ObservationOut)
def get_observation(obs_id: int, db: Session = Depends(get_db)):
    obs = db.query(Observation).get(obs_id)
    if not obs:
        raise HTTPException(status_code=404, detail="Observation not found")
    return obs

@app.put("/observations/{obs_id}", response_model=ObservationOut)
def update_observation(obs_id: int, update: ObservationUpdate, db: Session = Depends(get_db)):
    obs = db.query(Observation).get(obs_id)
    if not obs:
        raise HTTPException(status_code=404, detail="Observation not found")
    obs.notes = update.notes
    db.commit()
    db.refresh(obs)
    return obs

@app.delete("/observations/{obs_id}")
def delete_observation(obs_id: int, db: Session = Depends(get_db)):
    obs = db.query(Observation).get(obs_id)
    if not obs:
        raise HTTPException(status_code=404, detail="Observation not found")
    db.delete(obs)
    db.commit()
    return {"ok": True}
