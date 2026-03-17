from sqlalchemy.orm import Session
from typing import List
import models, schemas

def update_truck_location(db: Session, location: schemas.LocationUpdate):
    # Log the tracking point
    db_track = models.RouteTracking(
        truck_id=location.truck_id,
        latitude=location.latitude,
        longitude=location.longitude
    )
    db.add(db_track)
    
    # Update truck/driver current position based on relations (optional, let's update driver since driver is tracked)
    driver = db.query(models.Driver).filter(models.Driver.truck_id == location.truck_id).first()
    if driver:
        driver.current_lat = location.latitude
        driver.current_lon = location.longitude
        
    db.commit()
    return db_track

def get_shipments(db: Session):
    return db.query(models.Shipment).all()

def load_shipments_bulk(db: Session, shipments: List[schemas.ShipmentCreate]):
    for s in shipments:
        existing = db.query(models.Shipment).filter(models.Shipment.shipment_id == s.shipment_id).first()
        if not existing:
            db_s = models.Shipment(**s.model_dump())
            db.add(db_s)
    db.commit()

def get_truck_locations(db: Session):
    return db.query(models.Driver).filter(models.Driver.current_lat != None).all()
