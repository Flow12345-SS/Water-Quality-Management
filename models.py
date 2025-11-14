from sqlalchemy import Column, Integer, Float, String
from .database import Base

class WaterTest(Base):
    __tablename__ = "water_tests"

    id = Column(Integer, primary_key=True, index=True)
    ph = Column(Float, nullable=False)
    turbidity = Column(Float, nullable=False)
    tds = Column(Float, nullable=False)
    water_status = Column(String, nullable=False)
