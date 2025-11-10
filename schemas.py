from pydantic import BaseModel
from datetime import datetime

class ObservationBase(BaseModel):
    city: str
    country: str
    latitude: float
    longitude: float
    temperature_c: float
    windspeed_kmh: float
    observation_time: datetime
    notes: str | None = None

class ObservationCreate(BaseModel):
    city: str
    country: str
    notes: str | None = None

class ObservationUpdate(BaseModel):
    notes: str | None = None

class ObservationOut(ObservationBase):
    id: int
    class Config:
        orm_mode = True
