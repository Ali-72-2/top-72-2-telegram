
from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import db

router_fsm_anketa = Router()


# Стадии анкеты
class TrialForm(StatesGroup):
    name = State()
    age = State()
    phone = State()
    last_name = State()
    something_about_you = State()
    phone_region = State()
    anketa_id = State()

# Запуск анкеты
@router_fsm_anketa.message(Command("form"))
async def start_form(message: Message, state: FSMContext):
    await message.answer("Как тебя зовут?")
    await state.set_state(TrialForm.name)


# Шаг 1: Имя
@router_fsm_anketa.message(TrialForm.name)
async def get_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)

    await message.answer("Сколько тебе лет?")
    await state.set_state(TrialForm.age)


# Шаг 2: Возраст
@router_fsm_anketa.message(TrialForm.age)
async def get_age(message: Message, state: FSMContext):

    if not message.text.isdigit():
        await message.answer("Введи возраст цифрами!")
        return

    age = int(message.text)

    if age < 5 or age > 100:
        await message.answer("Введи корректный возраст от 5 до 100!")
        return

    await state.update_data(age=age)

    await message.answer("Введи свой номер телефона:")
    await state.set_state(TrialForm.phone)



@router_fsm_anketa.message(TrialForm.phone)
async def get_phone(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)
    await message.answer("Какая у тебя фамилия ?")
    await state.set_state(TrialForm.last_name)

@router_fsm_anketa.message(TrialForm.last_name)
async def get_last_name(message: Message, state: FSMContext):
    await message.answer("разкажи чтото о себе кратко:")
    await state.update_data(last_name=message.text)
    await state.set_state(TrialForm.something_about_you)

@router_fsm_anketa.message(TrialForm.something_about_you)
async def start_form(message: Message, state: FSMContext):
    await message.answer("напиши страну/ регион твое телефона (+yyy):")
    await state.update_data(something_about_you=message.text)
    await state.set_state(TrialForm.phone_region)


@router_fsm_anketa.message(TrialForm.phone_region)
async def get_phone_region(message: Message, state: FSMContext):
    await state.update_data(phone_region=message.text)

    await message.answer("Напиши ID анкеты:")
    await state.set_state(TrialForm.anketa_id)


@router_fsm_anketa.message(TrialForm.anketa_id)
async def get_anketa_id(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Введи ID цифрами!")
        return

    anketa_id = int(message.text)

    await state.update_data(anketa_id=anketa_id)
    data = await state.get_data()

    await message.answer(
        f"Анкета заполнена!\n\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Телефон: {data['phone']}\n"
        f"Фамилия: {data['last_name']}\n"
        f"О себе: {data['something_about_you']}\n"
        f"Регион телефона: {data['phone_region']}\n"
        f"ID анкеты: {data['anketa_id']}"
    )

    await db.add_data_db(
    name=data['name'],
    age=data['age'],
    phone=data['phone'],
    last_name=data['last_name'],
    something_about_you=data['something_about_you'],
    phone_region=data['phone_region'],
    anketa_id=data['anketa_id']
)
    

    await message.answer("Данные успешно добавлены!")
    await state.clear()
        
    


