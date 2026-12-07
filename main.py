from handlers import commands, echo, fsm_add_products, fsm_anketa
import asyncio
import logging
from config import dp, bot 
#from database import db
from database import db_hw

async def on_startup():
    await db_hw.init_db()
    await bot.send_message(chat_id=6913908235, text="Бот запущен ! ")

dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)
dp.include_router(router=fsm_anketa.router_fsm_anketa)

#echo 
dp.include_router(router=echo.router_echo)

dp.startup.register(on_startup)
if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))