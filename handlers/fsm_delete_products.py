
from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from handlers import buttons
from database import main_db


class DeleteProducts(StatesGroup):
    confirmation = State()


router_fsm_delete = Router()


# Первый хендлер: нажатие на кнопку удаления
@router_fsm_delete.callback_query(F.data.startswith('delete:'))
async def delete_start(call: CallbackQuery, state: FSMContext):
    product_id = call.data.split(':')[1]

    await state.update_data(product_id=product_id)

    await call.message.answer(
        'Вы уверены, что хотите удалить товар?',
        reply_markup=buttons.delete_confirm
    )

    await state.set_state(DeleteProducts.confirmation)
    await call.answer()


# Второй хендлер: подтверждение удаления
@router_fsm_delete.callback_query(
    DeleteProducts.confirmation,
    F.data == 'delete_yes'
)
async def delete_save(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    product_id = data['product_id']

    await main_db.delete_products_db(product_id)

    await call.message.answer('Товар успешно удалён!')
    await state.clear()
    await call.answer()


# Третий хендлер: отмена удаления
@router_fsm_delete.callback_query(
    DeleteProducts.confirmation,
    F.data == 'delete_no'
)
async def delete_cancel(call: CallbackQuery, state: FSMContext):
    await call.message.answer('Удаление отменено.')

    await state.clear()
    await call.answer()
