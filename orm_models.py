from datetime import datetime

from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime

from database import Base


class Car(Base):

    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    license_plate = Column(String(20), unique=True, nullable=False, index=True) #Search on database indexes
    make = Column(String(30), nullable=False)
    model = Column(String(30), nullable=False)
    year = Column(Integer, nullable=False)
    car_type = Column(String(30), nullable=False)
    fuel_type = Column(String(30), nullable=False)
    transmission = Column(String(30), nullable=False)
    daily_rate = Column(Float, nullable=False)
    available = Column(Boolean, default=True)
    mileage = Column(Integer, nullable=False)
    created_at =Column(DateTime, default=datetime.now())


