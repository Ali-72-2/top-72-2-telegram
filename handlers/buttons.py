from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='/menu')]
    ],
    resize_keyboard=True
)
menu_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='О нас', callback_data='about'),]
    ]
)

def product_action(product_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text='Редактировать', callback_data=f'edit:{product_id}'),]
        ]
    )

edit_fields = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Название', callback_data='field_name')],
        [InlineKeyboardButton(text='Цена', callback_data='field_price')],
        [InlineKeyboardButton(text='Описание', callback_data='field_description')],
        [InlineKeyboardButton(text='Категория', callback_data='field_category')],
    ]
)