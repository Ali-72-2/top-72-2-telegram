import aiosqlite
from database import querieshw

path_db = "database/anketa.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(querieshw.anketa_products)
        await conn.commit()
    print('База данных подключена ! ')

async def add_data_db(name, age, phone):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(querieshw.insert_data_anketa, (name, age, phone))
        await conn.commit()
