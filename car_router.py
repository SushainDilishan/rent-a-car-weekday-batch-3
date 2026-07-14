from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_session
from models import CarCreate, CarResponse
from services import CarService

router = APIRouter(prefix="/cars", tags=["Cars"])

car_service = CarService()

@router.post("", response_model=CarResponse, status_code=201)
async def create_car(car: CarCreate, session: AsyncSession = Depends(get_session)) -> CarResponse:
    return await car_service.create_car(session,car)

