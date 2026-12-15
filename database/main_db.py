from database import db
import aiosqlite
from database import queries
path_db = "database/bot.db"
async def delete_products_db(product_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.delete_product_detail, (product_id,))
        await conn.execute(queries.delete_product, (product_id,))
        await conn.commit()