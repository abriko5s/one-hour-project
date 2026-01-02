import asyncio
from sqlalchemy import select
from src.database.core import session_maker
from src.database.models import User

async def main():
    async with session_maker() as session:
        try:
            new_user = User(telegram_id=12345, username="TimerMaster", first_name="Daniil")
            session.add(new_user)
            await session.commit()
            print("Юзер создан!")
        except Exception as e:
            print(f'Ошибка (возможно юзер уже есть): {e}')

        result = await session.execute(select(User).where(User.telegram_id == 12345))
        user = result.scalar()
        if user:
            print(f'Работает! Нашли юзера: {user.username}')
        else:
            print('Ошибка')

if __name__ == "__main__":
    asyncio.run(main())