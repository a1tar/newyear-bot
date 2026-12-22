import asyncio
import json
import os
from datetime import datetime
from zoneinfo import ZoneInfo

from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from apscheduler.schedulers.asyncio import AsyncIOScheduler

# ================= НАСТРОЙКИ =================
BOT_TOKEN = "9234735397:AAEBbQ0iFW5RC3610CmhCO-d31WA-5GDLB8"

BATYR_ID = 5551870839   # Твой Telegram ID
UMIDA_ID = 5907640143   # Telegram ID Умиды

# Дата и время (Ташкентское время UTC+5)
TIMEZONE = ZoneInfo("Asia/Tashkent")
SEND_DATE = datetime(2027, 1, 1, 0, 0, 0, tzinfo=TIMEZONE)
TEASER_DATE = datetime(2026, 12, 31, 20, 0, 0, tzinfo=TIMEZONE)

DATA_FILE = "messages.json"
LANG_FILE = "langs.json"
# =============================================

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

LANGUAGES = [
    ("uz", "🇺🇿 O'zbekcha"),
    ("kaa", "Qaraqalpaqsha"),
    ("kk", "🇰🇿 Қазақша"),
    ("ru", "🇷🇺 Русский"),
    ("en", "🇬🇧 English"),
    ("tr", "🇹🇷 Türkçe"),
    ("ky", "🇰🇬 Кыргызча"),
    ("tg", "🇹🇯 Тоҷикӣ"),
    ("az", "🇦🇿 Azərbaycan"),
    ("uk", "🇺🇦 Українська"),
    ("ar", "🇸🇦 العربية"),
    ("fa", "🇮🇷 فارسی"),
    ("hi", "🇮🇳 हिन्दी"),
    ("zh", "🇨🇳 中文"),
    ("ja", "🇯🇵 日本語"),
    ("ko", "🇰🇷 한국어"),
    ("es", "🇪🇸 Español"),
    ("fr", "🇫🇷 Français"),
    ("de", "🇩🇪 Deutsch"),
    ("it", "🇮🇹 Italiano"),
    ("pt", "🇵🇹 Português"),
    ("pl", "🇵🇱 Polski"),
    ("ka", "🇬🇪 ქართული"),
    ("hy", "🇦🇲 Հայերեն"),
]

TEXTS = {
    "uz": {
        "welcome": "Salom, {name}! 🎄\n\nShunchaki {partner} uchun Yangi yil xabaringni yubor (matn, rasm, video, ovozli xabar yoki dumaloq video).\n\n**Istalgancha xabar** yuborishing mumkin — men hammasini saqlayman va **2027-yil 1-yanvar soat 00:00 da** tartib bilan yetkazaman! ✨",
        "partner_batyr": "Umida",
        "partner_umida": "Batir",
        "saved": "✅ Xabar **#{count}** saqlandi!\nJami kapsuladagi xabarlar ({partner} uchun): **{count} ta**\n\nBarchasi **2027-yil 1-yanvar soat 00:00 da** yuboriladi.",
        "btn_add": "➕ Yangi xabar qo'shish",
        "btn_countdown": "⏳ Teskari sanoq",
        "btn_settings": "⚙️ Sozlamalar",
        "change_lang_btn": "🌐 Tilni o'zgartirish",
        "settings_text": "⚙️ **Sozlamalar**\n\nTilni o'zgartirish uchun quyidagi tugmani bosing:",
        "send_next": "Keyingi xabarni yubor (matn, rasm, video yoki ovozli) — kapsulaga qo'shib qo'yaman! 📩",
        "countdown": "⏳ **Kapsula ochilishigacha qoldi:**\n\n🗓 {days} kun, {hours} soat, {minutes} daqiqa, {seconds} soniya\n\n✨ 2027-yil 1-yanvar soat 00:00 da ochiladi!",
        "teaser": "✨ **Kapsula deyarli tayyor!**\n\nIchida siz uchun **{count} ta** xabar kutmoqda 🔒\nAtigi **4 soatdan** keyin barchasi ochiladi!",
        "already_open": "Kapsula allaqachon ochilgan! Barcha xabarlar yetkazilgan 🎉",
        "already_open_alert": "Kapsula allaqachon ochilgan!",
        "deliver_header": "🎄 **2027-yil Yangi yilingiz bilan!**\nSizga {sender}dan **{count} ta** xabar keldi 👇",
        "deliver_item": "💌 **Xabar {i} / {total}**",
        "deliver_item_dated": "💌 **Xabar {i} / {total}**\n🕒 _{sent_at}_",
        "private": "Kechirasiz, bu faqat ikki kishi uchun yopiq vaqt kapsulasi 🔒",
    },
    "kaa": {
        "welcome": "Sálem, {name}! 🎄\n\nTek {partner} ushın Jańa jıl xabarıńdı jiber (tekst, súwret, video, dawıslı xabar yamasa dóńgelek video).\n\n**Qálegeninshe xabar** jiberiwiń múmkin — men hámmesin saqlayman hám **2027-jıl 1-yanvar saat 00:00 de** tártip penen jetkizemen! ✨",
        "partner_batyr": "Umida",
        "partner_umida": "Batır",
        "saved": "✅ Xabar **#{count}** saqlandı!\nJámi kapsuladaǵı xabarlar ({partner} ushın): **{count} dana**\n\nHámmesi **2027-jıl 1-yanvar saat 00:00 de** jiberiledi.",
        "btn_add": "➕ Jańa xabar qosıw",
        "btn_countdown": "⏳ Kerisine sanaq",
        "btn_settings": "⚙️ Sazlamalar",
        "change_lang_btn": "🌐 Tildi ózgertiw",
        "settings_text": "⚙️ **Sazlamalar**\n\nTildi ózgertiw ushın tómendegi túymeni basıń:",
        "send_next": "Keyingi xabardı jiber (tekst, súwret, video yamasa dawıslı) — kapsulaǵa qosıp qoyaman! 📩",
        "countdown": "⏳ **Kapsula ashılıwına qaldı:**\n\n🗓 {days} kún, {hours} saat, {minutes} minut, {seconds} sekund\n\n✨ 2027-jıl 1-yanvar saat 00:00 de ashıladı!",
        "teaser": "✨ **Kapsula derlik tayın!**\n\nIshinde siz ushın **{count} dana** xabar kútip tur 🔒\nTek **4 saattan** keyin hámmesi ashıladı!",
        "already_open": "Kapsula álleqashan ashılǵan! Barlıq xabarlar jetkizilgen 🎉",
        "already_open_alert": "Kapsula álleqashan ashılǵan!",
        "deliver_header": "🎄 **2027-jıl Jańa jılıńız benen!**\nSizge {sender}dan **{count} dana** xabar keldi 👇",
        "deliver_item": "💌 **Xabar {i} / {total}**",
        "deliver_item_dated": "💌 **Xabar {i} / {total}**\n🕒 _{sent_at}_",
        "private": "Keshiresiz, bul tek eki adam ushın jabıq waqıt kapsulası 🔒",
    },
    "kk": {
        "welcome": "Сәлем, {name}! 🎄\n\nЖай ғана {partner} үшін Жаңа жылдық хабарламаңды жібер (мәтін, фото, видео, дауыстық хабарлама немесе дөңгелек видео).\n\n**Қалағаныңша хабарлама** жібере аласың — мен бәрін сақтаймын да, **2027 жылғы 1 қаңтар сағат 00:00-де** ретімен жеткіземін! ✨",
        "partner_batyr": "Умида",
        "partner_umida": "Батыр",
        "saved": "✅ Хабарлама **#{count}** сақталды!\nБарлығы ({partner} үшін): **{count} дана**\n\nБарлығы **2027 жылғы 1 қаңтар сағат 00:00-де** жіберіледі.",
        "btn_add": "➕ Жаңа хабарлама қосу",
        "btn_countdown": "⏳ Кері санақ",
        "btn_settings": "⚙️ Баптаулар",
        "change_lang_btn": "🌐 Тілді өзгерту",
        "settings_text": "⚙️ **Баптаулар**\n\nТілді өзгерту үшін төмендегі түймені басыңыз:",
        "send_next": "Келесі хабарламаны жібер (мәтін, фото, видео немесе дауыстық) — капсулаға қосамын! 📩",
        "countdown": "⏳ **Капсула ашылуына қалды:**\n\n🗓 {days} күн, {hours} сағат, {minutes} минут, {seconds} секунд\n\n✨ 2027 жылғы 1 қаңтар сағат 00:00-де ашылады!",
        "teaser": "✨ **Капсула дерлік дайын!**\n\nІшінде сізді **{count}** хабарлама күтіп тұр 🔒\n**4 сағаттан** кейін бәрі ашылады!",
        "already_open": "Капсула ашылып қойған! Барлық хабарламалар жеткізілді 🎉",
        "already_open_alert": "Капсула ашылып қойған!",
        "deliver_header": "🎄 **Жаңа 2027 жыл құтты болсын!**\nСізге {sender} атынан **{count}** хабарлама келді 👇",
        "deliver_item": "💌 **Хабарлама {i} / {total}**",
        "deliver_item_dated": "💌 **Хабарлама {i} / {total}**\n🕒 _{sent_at}_",
        "private": "Кешіріңіз, бұл тек екі адамға арналған жабық уақыт капсуласы 🔒",
    },
    "ru": {
        "welcome": "Привет, {name}! 🎄\n\nПросто отправь мне своё новогоднее послание для {partner} (можно текст, фото, видео, голосовое или кружочек).\n\nМожешь отправлять **сколько угодно сообщений** — я сохраню их все и ровно **1 января 2027 года в 00:00** доставлю адресату по порядку! ✨",
        "partner_batyr": "Умиды",
        "partner_umida": "Батыра",
        "saved": "✅ Послание **#{count}** сохранено!\nВсего в твоей капсуле для {partner}: **{count} шт.**\n\nВсе они будут отправлены **1 января 2027 года в 00:00**.",
        "btn_add": "➕ Добавить сообщение",
        "btn_countdown": "⏳ Обратный отсчёт",
        "btn_settings": "⚙️ Настройки",
        "change_lang_btn": "🌐 Сменить язык",
        "settings_text": "⚙️ **Настройки**\n\nЧтобы изменить язык интерфейса, нажми кнопку ниже:",
        "send_next": "Отправляй следующее сообщение (текст, фото, видео или голосовое) — я добавлю его в капсулу! 📩",
        "countdown": "⏳ **До открытия капсулы осталось:**\n\n🗓 {days} дн., {hours} ч., {minutes} мин., {seconds} сек.\n\n✨ Откроется 1 января 2027 года в 00:00!",
        "teaser": "✨ **Капсула почти готова!**\n\nВнутри тебя уже ждёт **{count} шт.** посланий 🔒\nРовно через **4 часа** всё откроется!",
        "already_open": "Капсула уже открыта! Все послания доставлены 🎉",
        "already_open_alert": "Капсула уже открыта!",
        "deliver_header": "🎄 **С Новым 2027 годом!**\nТебе пришло посланий от {sender}: **{count} шт.** 👇",
        "deliver_item": "💌 **Послание {i} из {total}**",
        "deliver_item_dated": "💌 **Послание {i} из {total}**\n🕒 _{sent_at}_",
        "private": "Извини, это приватная капсула времени только для двоих 🔒",
    },
    "en": {
        "welcome": "Hi, {name}! 🎄\n\nJust send me your New Year message for {partner} (text, photo, video, voice, or video note).\n\nYou can send **as many messages as you want** — I will keep them safe and deliver them all in order on **January 1, 2027 at 00:00**! ✨",
        "partner_batyr": "Umida",
        "partner_umida": "Batyr",
        "saved": "✅ Message **#{count}** saved!\nTotal in your capsule for {partner}: **{count}**\n\nAll of them will be delivered on **January 1, 2027 at 00:00**.",
        "btn_add": "➕ Add message",
        "btn_countdown": "⏳ Countdown",
        "btn_settings": "⚙️ Settings",
        "change_lang_btn": "🌐 Change language",
        "settings_text": "⚙️ **Settings**\n\nTap the button below to change your language:",
        "send_next": "Send your next message (text, photo, video, or voice) — I'll add it to the capsule! 📩",
        "countdown": "⏳ **Time left until the capsule opens:**\n\n🗓 {days} days, {hours} hours, {minutes} min, {seconds} sec\n\n✨ Opens on January 1, 2027 at 00:00!",
        "teaser": "✨ **The capsule is almost ready!**\n\nYou have **{count}** message(s) waiting inside 🔒\nEverything opens in just **4 hours**!",
        "already_open": "The capsule is already open! All messages have been delivered 🎉",
        "already_open_alert": "The capsule is already open!",
        "deliver_header": "🎄 **Happy New Year 2027!**\nYou have **{count}** message(s) from {sender} 👇",
        "deliver_item": "💌 **Message {i} of {total}**",
        "deliver_item_dated": "💌 **Message {i} of {total}**\n🕒 _{sent_at}_",
        "private": "Sorry, this is a private time capsule for two people only 🔒",
    },
}


def load_json(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def get_user_lang(user_id):
    langs = load_json(LANG_FILE)
    return langs.get(str(user_id), "ru")


def set_user_lang(user_id, lang_code):
    langs = load_json(LANG_FILE)
    langs[str(user_id)] = lang_code
    save_json(LANG_FILE, langs)


def t(lang_code, key, **kwargs):
    lang_dict = TEXTS.get(lang_code, TEXTS["en"])
    text = lang_dict.get(key, TEXTS["en"][key])
    return text.format(**kwargs) if kwargs else text


def get_main_menu(lang_code):
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=t(lang_code, "btn_add"))],
            [
                KeyboardButton(text=t(lang_code, "btn_countdown")),
                KeyboardButton(text=t(lang_code, "btn_settings")),
            ],
        ],
        resize_keyboard=True,
    )


def get_lang_keyboard():
    builder = InlineKeyboardBuilder()
    for code, label in LANGUAGES:
        builder.button(text=label, callback_data=f"setlang:{code}")
    builder.adjust(2)
    return builder.as_markup()


def get_settings_keyboard(lang_code):
    builder = InlineKeyboardBuilder()
    builder.button(text=t(lang_code, "change_lang_btn"), callback_data="choose_lang")
    return builder.as_markup()


def get_action_keyboard(lang_code):
    builder = InlineKeyboardBuilder()
    builder.button(text=t(lang_code, "btn_add"), callback_data="add_more")
    return builder.as_markup()


def get_countdown_text(lang_code):
    now = datetime.now(TIMEZONE)
    if now >= SEND_DATE:
        return t(lang_code, "already_open")
    diff = SEND_DATE - now
    days = diff.days
    hours, rem = divmod(diff.seconds, 3600)
    minutes, seconds = divmod(rem, 60)
    return t(lang_code, "countdown", days=days, hours=hours, minutes=minutes, seconds=seconds)


ALL_ADD_BTNS = {v["btn_add"] for v in TEXTS.values()}
ALL_COUNTDOWN_BTNS = {v["btn_countdown"] for v in TEXTS.values()}
ALL_SETTINGS_BTNS = {v["btn_settings"] for v in TEXTS.values()}


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    user_id = message.from_user.id
    if user_id not in (BATYR_ID, UMIDA_ID):
        await message.answer(t("en", "private"))
        return

    await message.answer(
        "🌐 **Tilni tanlang / Tildi tańlań / Тілді таңдаңыз / Выберите язык / Choose language:**",
        parse_mode="Markdown",
        reply_markup=get_lang_keyboard(),
    )


@dp.callback_query(F.data == "choose_lang")
async def cb_choose_lang(callback: types.CallbackQuery):
    await callback.message.answer(
        "🌐 **Tilni tanlang / Tildi tańlań / Тілді таңдаңыз / Выберите язык / Choose language:**",
        parse_mode="Markdown",
        reply_markup=get_lang_keyboard(),
    )
    await callback.answer()


@dp.callback_query(F.data.startswith("setlang:"))
async def cb_set_lang(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    if user_id not in (BATYR_ID, UMIDA_ID):
        await callback.answer()
        return

    lang_code = callback.data.split(":")[1]
    set_user_lang(user_id, lang_code)

    name = (
        "Batır" if user_id == BATYR_ID and lang_code in ("uz", "kaa", "en")
        else ("Батыр" if user_id == BATYR_ID else ("Umida" if lang_code in ("uz", "kaa", "en") else "Умида"))
    )
    partner = t(lang_code, "partner_batyr" if user_id == BATYR_ID else "partner_umida")

    await callback.message.answer(
        t(lang_code, "welcome", name=name, partner=partner),
        parse_mode="Markdown",
        reply_markup=get_main_menu(lang_code),
    )
    await callback.answer()


@dp.callback_query(F.data == "add_more")
async def cb_add_more(callback: types.CallbackQuery):
    lang_code = get_user_lang(callback.from_user.id)
    if datetime.now(TIMEZONE) >= SEND_DATE:
        await callback.answer(t(lang_code, "already_open_alert"), show_alert=True)
        return
    await callback.message.answer(t(lang_code, "send_next"))
    await callback.answer()


@dp.message(F.text.in_(ALL_ADD_BTNS))
async def menu_add(message: types.Message):
    if message.from_user.id not in (BATYR_ID, UMIDA_ID):
        return
    lang_code = get_user_lang(message.from_user.id)
    if datetime.now(TIMEZONE) >= SEND_DATE:
        await message.answer(t(lang_code, "already_open"))
        return
    await message.answer(t(lang_code, "send_next"))


@dp.message(F.text.in_(ALL_COUNTDOWN_BTNS))
async def menu_countdown(message: types.Message):
    if message.from_user.id not in (BATYR_ID, UMIDA_ID):
        return
    lang_code = get_user_lang(message.from_user.id)
    await message.answer(get_countdown_text(lang_code), parse_mode="Markdown")


@dp.message(F.text.in_(ALL_SETTINGS_BTNS))
async def menu_settings(message: types.Message):
    if message.from_user.id not in (BATYR_ID, UMIDA_ID):
        return
    lang_code = get_user_lang(message.from_user.id)
    await message.answer(
        t(lang_code, "settings_text"),
        parse_mode="Markdown",
        reply_markup=get_settings_keyboard(lang_code),
    )


# Приём любого послания (теперь с сохранением даты и времени)
@dp.message()
async def save_message(message: types.Message):
    user_id = message.from_user.id
    if user_id not in (BATYR_ID, UMIDA_ID):
        return

    lang_code = get_user_lang(user_id)
    if datetime.now(TIMEZONE) >= SEND_DATE:
        await message.answer(t(lang_code, "already_open"))
        return

    data = load_json(DATA_FILE)
    uid = str(user_id)

    if uid not in data or not isinstance(data[uid], list):
        data[uid] = []

    sent_at = datetime.now(TIMEZONE).strftime("%d.%m.%Y %H:%M")

    data[uid].append({
        "chat_id": message.chat.id,
        "message_id": message.message_id,
        "sent_at": sent_at,
    })
    save_json(DATA_FILE, data)

    count = len(data[uid])
    partner = t(lang_code, "partner_batyr" if user_id == BATYR_ID else "partner_umida")

    await message.answer(
        t(lang_code, "saved", count=count, partner=partner),
        parse_mode="Markdown",
        reply_markup=get_action_keyboard(lang_code),
    )


# Подсказка-анонс (трейлер) 31 декабря в 20:00
async def send_teaser():
    data = load_json(DATA_FILE)
    batyr_count = len(data.get(str(BATYR_ID), []))
    umida_count = len(data.get(str(UMIDA_ID), []))

    for user_id, count in [(UMIDA_ID, batyr_count), (BATYR_ID, umida_count)]:
        lang_code = get_user_lang(user_id)
        try:
            await bot.send_message(
                user_id,
                t(lang_code, "teaser", count=count),
                parse_mode="Markdown",
            )
        except Exception as e:
            print(f"Ошибка анонса для {user_id}: {e}")


# Доставка с эффектом "печатается...", датой и временем
async def deliver_to_user(target_id, msgs, sender_batyr: bool):
    if not msgs:
        return
    lang_code = get_user_lang(target_id)
    if sender_batyr:
        sender_name = "Batır" if lang_code in ("uz", "kaa", "en") else "Батыр"
    else:
        sender_name = "Umida" if lang_code in ("uz", "kaa", "en") else "Умида"

    total = len(msgs)
    try:
        await bot.send_chat_action(target_id, "typing")
        await asyncio.sleep(2)
        await bot.send_message(
            target_id,
            t(lang_code, "deliver_header", sender=sender_name, count=total),
            parse_mode="Markdown",
        )
        for i, msg in enumerate(msgs, start=1):
            await bot.send_chat_action(target_id, "typing")
            await asyncio.sleep(2.5)

            sent_at = msg.get("sent_at")
            if sent_at:
                header = t(lang_code, "deliver_item_dated", i=i, total=total, sent_at=sent_at)
            else:
                header = t(lang_code, "deliver_item", i=i, total=total)

            await bot.send_message(
                target_id,
                header,
                parse_mode="Markdown",
            )
            await asyncio.sleep(1)
            await bot.copy_message(
                chat_id=target_id,
                from_chat_id=msg["chat_id"],
                message_id=msg["message_id"],
            )
            await asyncio.sleep(1.5)
    except Exception as e:
        print(f"Ошибка отправки пользователю {target_id}: {e}")


async def deliver_messages():
    data = load_json(DATA_FILE)
    await asyncio.gather(
        deliver_to_user(UMIDA_ID, data.get(str(BATYR_ID), []), sender_batyr=True),
        deliver_to_user(BATYR_ID, data.get(str(UMIDA_ID), []), sender_batyr=False),
    )


async def main():
    scheduler = AsyncIOScheduler(timezone=TIMEZONE)
    if datetime.now(TIMEZONE) < TEASER_DATE:
        scheduler.add_job(send_teaser, "date", run_date=TEASER_DATE)
    scheduler.add_job(deliver_messages, "date", run_date=SEND_DATE)
    scheduler.start()

    print(f"Бот запущен!")
    print(f"Анонс: {TEASER_DATE.strftime('%d.%m.%Y %H:%M:%S')}")
    print(f"Доставка: {SEND_DATE.strftime('%d.%m.%Y %H:%M:%S')}")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())