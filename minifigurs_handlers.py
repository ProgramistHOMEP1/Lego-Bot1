import asyncio
from aiogram import Router, F
from aiogram.types import BotCommand, FSInputFile, Message, InputMediaPhoto
from aiogram import types
from random import choice
from random import randint,choice
from inline_buttons import main_inline_keyboard,wishlists_keyboard,minifigures_keyboard
import pymongo
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from data_baze import db_users,States
from pprint import pprint
from config import mybot
import os
from picture_utils import crop_to_rectangle, paste_picture_to_wishlist
from os import remove
from picture_utils import set_wish_list_image_name
from inline_buttons import cansel, new_minifigures_wishlist_keyboard, delete_minifigures_from_wishlist_keyboard, back_to_main_keyboard





minifigurs_router = Router()

@minifigurs_router.message(F.text=="Функции минифигурок")
async def command_ping(action):
    await action.answer(f"Функции минифигурок",reply_markup=minifigures_keyboard)


# -------------Добавление фигурки в виш лист-------------

@minifigurs_router.callback_query(F.data == "btn_add_minifigure_to_wishlist")
async def process_name(action,state: FSMContext):
    user = db_users.find_one(filter={
        "tg_id": action.from_user.id
    })
    names = []
    for wish_list in user["wish_lists"]:
        # names =  [names + f"- `{wish_list['name']}` \n"]
        names.append(wish_list['name'])
    await action.message.edit_text(f"Выберите вишлист, в который хотите добавить минифигурку",reply_markup=new_minifigures_wishlist_keyboard(wish_lists=names),parse_mode="Markdown")
    await state.set_state(States.waiting_wishlist_name_to_add_minifigure)



@minifigurs_router.callback_query(F.data.startswith("new_minifigure_to_"))
async def process_name(action,state: FSMContext):
    wish_list_name = action.data.replace("new_minifigure_to_", "")
    user = db_users.find_one(filter={
        "tg_id": action.from_user.id
    })

    find_wish_list = ""
    for wish_list in user["wish_lists"]:
        if wish_list["name"]==wish_list_name:
            find_wish_list = wish_list
            break
    if find_wish_list=="":
            await action.message.answer_photo(FSInputFile("Sistemimages/Обезьянкасреднийпалец.jpg"),caption="Пеши граматно, балбес!",reply_markup=cansel)
            return None
    if len(os.listdir(f"users_minifigures_photos/{action.from_user.id}/{wish_list_name}"))<30:
        await action.message.edit_text(f"Отправьте фотографию минифигурки, которую хотите добавить в виш-лист «{wish_list_name}»",reply_markup=cansel)
        await state.set_state(States.waiting_minifigure_picture_to_add)
        await state.update_data(wish_list_name=wish_list_name)
    else:
        await action.message.edit_text(f"Извините, похоже в Вашем виш-листе «{wish_list_name}» закончилось место для новых минифигурок!\n Удалите минифигурки из этого виш-листа, или добавьте новый виш-лист!",reply_markup=main_inline_keyboard)
        await state.clear()

@minifigurs_router.message(States.waiting_minifigure_picture_to_add)
async def process_name(action,state: FSMContext):
    minifigure_photo = (action.photo[-1])
    pprint(minifigure_photo)
    user_picture = await mybot.get_file(minifigure_photo.file_id)
    full_data = await state.get_data()
    number_my_pic = len(os.listdir(f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}"))
    await mybot.download_file(user_picture.file_path,f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/{number_my_pic}.png")
    crop_to_rectangle(source_picture_path=f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/{number_my_pic}.png", 
                      result_picture_path=f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/{number_my_pic}.png")

    paste_picture_to_wishlist(
        path_to_picture=f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/{number_my_pic}.png",
        number=number_my_pic,
        path_to_wishlist=f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/wishlist.png")

    await state.clear()
    await action.delete()
    user = db_users.find_one(filter={
            "tg_id": action.main_message_id
    })


    media = InputMediaPhoto(media=FSInputFile(f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/wishlist.png"),caption="Минифигурка успешно добавлена в виш-лист!")
    await mybot.edit_message_media(
        media=media,
        reply_markup=back_to_main_keyboard,
        message_id=user["main_message_id"],
        chat_id=action.chat.id
        )
    # await action.edit_text(f"Минифигурка успешно добавлена в виш-лист «{full_data['wish_list_name']}»!",reply_markup=minifigures_keyboard)

# ----------------------------------------УДАЛЕНИЕ ФИГУРКИ ИЗ ВИШ ЛИСТА-----------------
@minifigurs_router.callback_query(F.data == ("btn_delete_minifigure_from_wishlist"))
async def process_name(action,state: FSMContext):
    user = db_users.find_one(filter={
        "tg_id": action.from_user.id
    })
    names = []
    for wish_list in user["wish_lists"]:
        names.append(wish_list['name'])
    await action.message.edit_text(f"Выберите виш-лист из которого хотите удалить минифигурку",reply_markup=delete_minifigures_from_wishlist_keyboard(wish_lists=names),parse_mode="Markdown")
    await state.set_state(States.waiting_wishlist_name_to_delite_minifigure)

@minifigurs_router.callback_query(F.data.startswith("delete_minifigures_from_"))
async def process_name(action: Message,state: FSMContext):
    wish_list_name = action.data.replace("delete_minifigures_from_", "")
    
    path = (f"users_minifigures_photos/{action.from_user.id}")
    everything_about_user = (os.listdir(path))
    if wish_list_name in everything_about_user:
        media = InputMediaPhoto(media=FSInputFile(f"users_minifigures_photos/{action.from_user.id}/{wish_list_name}/wishlist.png"),caption="Выберите номер минифигурки для удаления")
        wishlist_message = await action.message.edit_media(media,reply_markup=cansel)
        await state.update_data(wishlist_message_id=wishlist_message.message_id)
        await state.set_state(States.waiting_minifigure_number_to_delite)
        await state.update_data(wish_list_name=wish_list_name)
    else:
        await action.message.edit_text(f"Извините, похоже такого виш-листа не существует!",reply_markup=minifigures_keyboard)


# Домашнее задание::

# При удалении фигурки из вишлиста по нажатию на кнопку самого вишлиста 
# получать название вишлиста из callback_data кнопки (ТАКЖЕ КАК БЫЛО В ДОБАВЛЕНИИ)



@minifigurs_router.message(States.waiting_minifigure_number_to_delite)
async def process_name(action,state: FSMContext):
    full_data = await state.get_data()
    # full_data['wishlist_massege'].delete() # УДАЛЕНИЕ СООБЩЕНИЯ
    await mybot.delete_message(message_id=full_data["wishlist_message_id"],chat_id=action.from_user.id)
    path = (f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}")
    all_wish_list_files = (os.listdir(path))
    file_name = all_wish_list_files[int(action.text)]
    os.remove(f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/{file_name}")
    # ПЕРЕСБОРКА ВИШЛИСТА
    set_wish_list_image_name(full_data['wish_list_name'],f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/wishlist.png")
    all_wish_list_files = (os.listdir(path))
    for index, picture_name in enumerate(all_wish_list_files):
        if index>0:
            paste_picture_to_wishlist(
                path_to_picture=f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/{picture_name}",
                number=index,
                path_to_wishlist=f"users_minifigures_photos/{action.from_user.id}/{full_data['wish_list_name']}/wishlist.png")
    await action.message.edit_text(f"Фигурка с номером {action.text} из виш-листа {full_data['wish_list_name']} удалена!",reply_markup=minifigures_keyboard)