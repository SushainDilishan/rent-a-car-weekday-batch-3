from sqlalchemy.ext.asyncio import AsyncSession
from starlette.exceptions import HTTPException

from models import CarCreate, CarResponse
from repositories import CarRepository


class CarService:

    def __init__(self):
        self.repository = CarRepository()


    async def create_car(self, session: AsyncSession, car: CarCreate) -> CarResponse:

        try:
            db_car = await self.repository.create(session, car)

            await session.commit()
            await session.refresh(db_car)

            return CarResponse.model_validate(db_car)
        except Exception as e:
            await session.rollback()
            raise HTTPException(status_code=500, detail=f"Failed to create car : {str(e)}")