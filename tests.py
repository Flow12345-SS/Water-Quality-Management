from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter()

def classify_water(ph: float, turbidity: float, tds: float):
    if 6.5 <= ph <= 8.5 and turbidity < 5 and tds < 500:
        return "Safe for Drinking ✅"
    else:
        return "Not Safe for Drinking ❌"

@router.post("/tests", response_model=schemas.WaterTestResponse)
def create_test(data: schemas.WaterTestCreate, db: Session = Depends(get_db)):
    status = classify_water(data.ph, data.turbidity, data.tds)
    new_test = models.WaterTest(ph=data.ph, turbidity=data.turbidity, tds=data.tds, water_status=status)
    db.add(new_test)
    db.commit()
    db.refresh(new_test)
    return new_test

@router.get("/tests", response_model=list[schemas.WaterTestResponse])
def get_tests(db: Session = Depends(get_db)):
    return db.query(models.WaterTest).all()
