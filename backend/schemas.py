from pydantic import BaseModel
from typing import Optional, List

class FareCalcRequest(BaseModel):
    distance_km: float
    passengers: int = 1
    is_night: bool = False

class FareCalcResponse(BaseModel):
    base_fare: float
    distance_charge: float
    night_surcharge: float
    total_per_person: float
    total_all_passengers: float

class RouteStopOut(BaseModel):
    stop_name: str
    stop_order: int
    class Config:
        from_attributes = True

class RouteOut(BaseModel):
    id: int
    name: str
    distance_km: float
    duration_min: float
    stops: List[RouteStopOut] = []
    class Config:
        from_attributes = True

class ReportCreate(BaseModel):
    plate_number: Optional[str] = None
    route_name: Optional[str] = None
    incident_type: str
    description: str

class ReportOut(BaseModel):
    id: int
    plate_number: Optional[str]
    route_name: Optional[str]
    incident_type: str
    status: str
    class Config:
        from_attributes = True