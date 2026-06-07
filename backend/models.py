from sqlalchemy import Column, Integer, String, Float, Boolean, Text, Enum, DateTime
from sqlalchemy.sql import func
from database import Base

class FareSetting(Base):
    __tablename__ = "fare_settings"
    id              = Column(Integer, primary_key=True)
    base_fare       = Column(Float, default=13.00)
    base_km         = Column(Float, default=1.00)
    per_km_rate     = Column(Float, default=1.80)
    night_surcharge = Column(Float, default=0.10)
    is_active       = Column(Boolean, default=True)

class Route(Base):
    __tablename__ = "routes"
    id           = Column(Integer, primary_key=True)
    name         = Column(String(150))
    distance_km  = Column(Float)
    duration_min = Column(Integer)
    is_active    = Column(Boolean, default=True)

class RouteStop(Base):
    __tablename__ = "route_stops"
    id         = Column(Integer, primary_key=True)
    route_id   = Column(Integer)
    stop_name  = Column(String(100))
    stop_order = Column(Integer)

class Report(Base):
    __tablename__ = "reports"
    id            = Column(Integer, primary_key=True)
    plate_number  = Column(String(20))
    route_name    = Column(String(150))
    incident_type = Column(String(50))
    description   = Column(Text)
    status        = Column(String(20), default='pending')
    created_at    = Column(DateTime, server_default=func.now())