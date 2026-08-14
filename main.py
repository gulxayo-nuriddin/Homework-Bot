import asyncio
import re
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

TOKEN = "Bu yerga token qoyilardi lekin gitHubda maxfiylikni saqlash un qoymadim ustoz"

bot = Bot(token=TOKEN)
dp = Dispatcher()

URL_REGEX = re.compile(
    r'(https?://\S+|www\.\S+|t\.me/\S+|telegram\.me/\S+|[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})',
    re.IGNORECASE
)

BAD_WORDS = ["ahmoq", "jinni", "tentak", "scam", "reklama", "haqorat"]


def has_link_text(message: Message) -> bool:
    """Xabarda link bor-yo'qligini tekshiradi (Entities va Regex orqali)."""
    entities = message.entities or message.caption_entities
    if entities:
        for entity in entities:
            if entity.type in ["url", "text_link"]:
                return True
    
    text = message.text or message.caption or ""
    return bool(URL_REGEX.search(text))


def has_bad_word(message: Message) -> bool:
    """Xabarda taqiqlangan so'zlar bor-yo'qligini tekshiradi."""
    text = (message.text or message.caption or "").lower()
    for word in BAD_WORDS:
        if word.lower() in text:
            return True
    return False


@dp.edited_message(F.chat.type.in_(["group", "supergroup"]))
async def edit_message_handler(message: Message):
    
    if has_link_text(message):
        try:
            await message.delete()
            return
        except Exception as e:
            logging.error(f"Tahrirlangan linkni o'chirishda xatolik: {e}")

    # Taqiqlangan so'z tekshiruvi
    if has_bad_word(message):
        try:
            await message.delete()
            return
        except Exception as e:
            logging.error(f"Tahrirlangan taqiqlangan so'zni o'chirishda xatolik: {e}")


@dp.message(F.chat.type.in_(["group", "supergroup"]))
async def all_messages(message: Message):
    if message.new_chat_members:
        for member in message.new_chat_members:
            if member.id != bot.id:
                await message.reply(
                    f"Assalomu alaykum, {member.full_name}! Guruhimizga xush kelibsiz!",
                    message_effect_id='5107584321108051014'
                )
        return

    if message.left_chat_member:
        return

    if has_link_text(message):
        try:
            await message.delete()
            warn = await message.reply("⚠️ Guruhda link tarqatish taqiqlangan!")
            await asyncio.sleep(4)
            await warn.delete()
            return
        except Exception as e:
            logging.error(f"Linkni o'chirishda xatolik: {e}")

    if has_bad_word(message):
        try:
            await message.delete()
            warn = await message.reply("⚠️ Guruhda taqiqlangan so'z ishlatish mumkin emas!")
            await asyncio.sleep(4)
            await warn.delete()
            return
        except Exception as e:
            logging.error(f"Taqiqlangan so'zni o'chirishda xatolik: {e}")

    from_user = message.from_user
    if from_user and from_user.id in [5714339669, 5833010299, 6484835521, 7318264933]:
        await message.reply(
            "sabr",
            message_effect_id='5107584321108051014'
        )
        return

async def main():
    logging.basicConfig(level=logging.INFO)
    print("Bot ishga tushdi...")
    await bot.delete_webhook(drop_pending_updates=True)
    
    await dp.start_polling(
        bot,
        allowed_updates=["message", "edited_message", "chat_member", "my_chat_member"]
    )

if __name__ == "__main__":
    asyncio.run(main())