from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Observation(Base):
    __tablename__ = 'observations'
    id = Column(Integer, primary_key=True, index=True)
    city = Column(String)
    country = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    temperature_c = Column(Float)
    windspeed_kmh = Column(Float)
    observation_time = Column(DateTime)
    notes = Column(Text, nullable=True)
