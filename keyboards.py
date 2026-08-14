from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def settings_keyboard(guruh):
    """
    guruh holatiga qarab tugmalarni ko'rsatish
    guruh[3] -> is_welcome
    guruh[4] -> is_join_delete
    guruh[5] -> is_link_delete
    """
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Salomlashuv  xabari: " + (" ✅ Yoqilgan" if guruh[3] else " ❌ O'chirilgan"),
                    callback_data="settings_is_welcome",
                    style="danger"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Kirdi/chiqdi xabarlari: " + (" ✅ Yoqilgan" if guruh[4] else " ❌ O'chirilgan"),
                    callback_data="settings_is_join_delete",
                    style="success"
                )
            ],
            [
                InlineKeyboardButton(
                    text="Reklama bloklash: " + (" ✅ Yoqilgan" if guruh[5] else " ❌ O'chirilgan"),
                    callback_data="settings_is_link_delete",
                    style="primary"
                )
            ]
        ]
    )