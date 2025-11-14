from pydantic import BaseModel

class WaterTestCreate(BaseModel):
    ph: float
    turbidity: float
    tds: float

class WaterTestResponse(BaseModel):
    id: int
    ph: float
    turbidity: float
    tds: float
    water_status: str

    class Config:
        orm_mode = True
