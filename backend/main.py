from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="TrikeFare PH API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "TrikeFare PH API is running 🛺"}

@app.post("/api/calculate-fare", response_model=schemas.FareCalcResponse)
def calculate_fare(req: schemas.FareCalcRequest, db: Session = Depends(get_db)):
    settings = db.query(models.FareSetting).filter_by(is_active=True).first()
    if not settings:
        raise HTTPException(status_code=404, detail="Fare settings not found")
    base         = settings.base_fare
    extra_km     = max(0, req.distance_km - settings.base_km)
    dist_charge  = round(extra_km * settings.per_km_rate, 2)
    subtotal     = base + dist_charge
    night_charge = round(subtotal * settings.night_surcharge, 2) if req.is_night else 0
    per_person   = round(subtotal + night_charge, 2)
    return schemas.FareCalcResponse(
        base_fare=base,
        distance_charge=dist_charge,
        night_surcharge=night_charge,
        total_per_person=per_person,
        total_all_passengers=round(per_person * req.passengers, 2)
    )

@app.get("/api/routes")
def get_routes(db: Session = Depends(get_db)):
    routes = db.query(models.Route).filter_by(is_active=True).all()
    result = []
    for r in routes:
        stops = (db.query(models.RouteStop)
                   .filter_by(route_id=r.id)
                   .order_by(models.RouteStop.stop_order).all())
        result.append({
            "id": r.id, "name": r.name,
            "distance_km": r.distance_km, "duration_min": r.duration_min,
            "stops": [{"stop_name": s.stop_name, "stop_order": s.stop_order} for s in stops]
        })
    return result

@app.post("/api/reports", response_model=schemas.ReportOut)
def submit_report(report: schemas.ReportCreate, db: Session = Depends(get_db)):
    new_report = models.Report(**report.dict())
    db.add(new_report)
    db.commit()
    db.refresh(new_report)
    return new_report

@app.get("/api/reports", response_model=List[schemas.ReportOut])
def get_reports(db: Session = Depends(get_db)):
    return db.query(models.Report).order_by(models.Report.created_at.desc()).all()