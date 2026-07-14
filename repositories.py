from sqlalchemy.ext.asyncio import AsyncSession

from models import CarCreate
from orm_models import Car


class CarRepository:


    async def create(self, session: AsyncSession, car: CarCreate) -> Car:


        car_record = Car(
            license_plate=car.license_plate,
            make=car.make,
            model=car.model,
            year=car.year,
            car_type=car.car_type,
            fuel_type=car.fuel_type,
            transmission=car.transmission,
            daily_rate=car.daily_rate,
            mileage=car.mileage
        )

        session.add(car_record)
        await session.flush()
        return car_record