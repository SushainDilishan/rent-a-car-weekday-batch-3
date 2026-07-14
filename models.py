from datetime import datetime

from pydantic import BaseModel, Field


class CarCreate(BaseModel):

    license_plate: str = Field(...,min_length=3, max_length=30)
    make: str = Field(..., min_length=2, max_length=30)
    model: str = Field(..., min_length=2, max_length=30)
    year: int = Field(..., ge=2000)
    car_type: str = Field(..., min_length=2, max_length=30)
    fuel_type: str = Field(..., min_length=2, max_length=30)
    transmission: str = Field(..., min_length=2, max_length=30)
    available: bool = True
    daily_rate: float = Field(..., ge=0)
    mileage: int = Field(..., ge=0)

class CarResponse(BaseModel):

    id: int
    license_plate: str
    make: str
    model: str
    year: int
    car_type: str
    fuel_type: str
    transmission: str
    daily_rate: float
    available: bool
    mileage: int
    created_at: datetime

    class Config:
        from_attributes = True