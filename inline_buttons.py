from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton



main_inline_keyboard = InlineKeyboardMarkup(inline_keyboard=[
[InlineKeyboardButton(text="Функции виш-листов", callback_data="btn_wish_lists"),InlineKeyboardButton(text="Функции минифигурок", callback_data="btn_minifigures")],


])




wishlists_keyboard = InlineKeyboardMarkup(inline_keyboard=[
[InlineKeyboardButton(text="Добавить виш-лист", callback_data="btn_add_wishlist", style="success"),InlineKeyboardButton(text="Удалить виш-лист", callback_data="btn_delete_wishlist", style="danger")],
[InlineKeyboardButton(text="Просмотр виш-листа", callback_data="btn_check_wishlist", style="primary")],
[InlineKeyboardButton(text="Главное меню", callback_data="btn_main_menu")]



])

minifigures_keyboard = InlineKeyboardMarkup(inline_keyboard=[
[InlineKeyboardButton(text="Добавить фигурку в виш-лист", callback_data="btn_add_minifigure_to_wishlist", style="success"),InlineKeyboardButton(text="Удалить фигурку из виш-листа", callback_data="btn_delete_minifigure_from_wishlist", style="danger")],
[InlineKeyboardButton(text="Главное меню", callback_data="btn_main_menu")]



])

cansel = InlineKeyboardMarkup(inline_keyboard=[
[InlineKeyboardButton(text="Отмена действия", callback_data="btn_cansel", style="danger")]

])

back_to_main_keyboard = InlineKeyboardMarkup(inline_keyboard=[
[InlineKeyboardButton(text="Вернуться в главное меню", callback_data="btn_main_menu_delete", style="success")]

])
def new_minifigures_wishlist_keyboard(wish_lists):
    keyboard = []
    for wish_list in wish_lists:
        button = [InlineKeyboardButton(text=wish_list, callback_data=f"new_minifigure_to_{wish_list}")]
        keyboard.append(button)
    keyboard.append([InlineKeyboardButton(text="Отмена действия", callback_data="btn_cansel", style="danger")])
    all_wishlists = InlineKeyboardMarkup(inline_keyboard=keyboard)
    return all_wishlists


def delete_minifigures_from_wishlist_keyboard(wish_lists):
    keyboard = []
    for wish_list in wish_lists:
        button = [InlineKeyboardButton(text=wish_list, callback_data=f"delete_minifigures_from_{wish_list}")]
        keyboard.append(button)
    keyboard.append([InlineKeyboardButton(text="Отмена действия", callback_data="btn_cansel", style="danger")])
    all_wishlists = InlineKeyboardMarkup(inline_keyboard=keyboard)
    return all_wishlists


# def choose_minifigure_number_to_delete(wish_list):
