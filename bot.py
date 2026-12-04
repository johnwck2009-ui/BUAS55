import logging
import os
import random

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

BOT_NAME = "BUAS55"

SECTIONS = {
    "history": {
        "title": "🏓 History of Table Tennis",
        "pages": [
            "<b>How it began</b>\n\nTable tennis developed in England during the late 19th century. It began as an indoor pastime inspired by lawn tennis, with people improvising tables, paddles and balls from everyday objects.",
            "<b>From parlour game to organised sport</b>\n\nAs the game became more popular, equipment and rules gradually became standardised. Celluloid balls and purpose-made rackets helped shape the modern game.",
            "<b>The international era</b>\n\nThe International Table Tennis Federation (ITTF) was founded in 1926. The first World Table Tennis Championships were held in London that same year.",
            "<b>Olympic milestone</b>\n\nTable tennis made its Olympic debut at the Seoul 1988 Games. Since then, it has become a major international competition, featuring singles and team events, with mixed doubles added at Tokyo 2020.",
        ],
    },
    "players": {
        "title": "👤 Legendary Players",
        "pages": [
            "<b>Jan-Ove Waldner 🇸🇪</b>\n\nOften called the Mozart of table tennis, Waldner is celebrated for his touch, timing and tactical creativity. He won Olympic singles gold at Barcelona 1992.",
            "<b>Deng Yaping 🇨🇳</b>\n\nOne of the most successful players in the sport's history, Deng won four Olympic gold medals across the 1992 and 1996 Games.",
            "<b>Ma Long 🇨🇳</b>\n\nKnown for his consistency and powerful two-winged game, Ma Long became the first male player to complete two Olympic singles title wins, at Rio 2016 and Tokyo 2020.",
            "<b>Zhang Jike 🇨🇳</b>\n\nZhang Jike completed the career Grand Slam in 2012 by winning the Olympic singles title, World Championships and World Cup singles title.",
            "<b>Timo Boll 🇩🇪</b>\n\nA leading figure in European table tennis, Boll is known for his spin variation, athletic play and long international career.",
            "<b>Mima Ito 🇯🇵</b>\n\nIto is recognised for her fast, close-to-the-table style and was part of Japan's mixed doubles gold-medal team at Tokyo 2020.",
        ],
    },
    "championships": {
        "title": "🏆 Major Championships",
        "pages": [
            "<b>Olympic Table Tennis</b>\n\nTable tennis became an Olympic sport at Seoul 1988. Olympic events have included singles and team competitions, with mixed doubles introduced at Tokyo 2020.",
            "<b>World Table Tennis Championships</b>\n\nOrganised by the ITTF, the World Championships are among the sport's most prestigious events. The first edition took place in London in 1926.",
            "<b>ITTF World Cup</b>\n\nThe World Cup has been an important international title in table tennis, bringing together leading players in a high-level competition.",
            "<b>WTT Events</b>\n\nThe World Table Tennis (WTT) series includes international events such as WTT Grand Smash, Champions and Contender tournaments, forming part of the modern professional circuit.",
        ],
    },
    "records": {
        "title": "📊 Records & Achievements",
        "pages": [
            "<b>Olympic history</b>\n\nChina has been the dominant nation in Olympic table tennis, winning the large majority of gold medals since the sport's Olympic introduction in 1988.",
            "<b>Career Grand Slam</b>\n\nIn table tennis, a singles career Grand Slam generally refers to winning the Olympic singles title, the World Championships singles title and the World Cup singles title.",
            "<b>Historic firsts</b>\n\nJan-Ove Waldner won Olympic men's singles gold in 1992, becoming the first non-Asian player to win that Olympic title.",
            "<b>Team achievement</b>\n\nTable tennis is both an individual and team sport. Major international team events give players the chance to represent their countries together.",
        ],
    },
    "rules": {
        "title": "📖 Rules & Knowledge",
        "pages": [
            "<b>How to win a game</b>\n\nA standard game is played to 11 points. A player or pair must win by at least two points. At 10–10, play continues until one side leads by two.",
            "<b>Serving</b>\n\nThe ball must rest freely on the open palm of the stationary free hand. It is tossed near vertically at least 16 cm without spin, then struck as it falls.",
            "<b>Changing serve</b>\n\nPlayers usually serve two points each in turn. When the score reaches 10–10, service changes after every point.",
            "<b>Singles and doubles</b>\n\nSingles is played one against one. In doubles, partners take turns striking the ball, and the serve must travel diagonally from the server's right half-court to the receiver's right half-court.",
            "<b>Match format</b>\n\nMatches are commonly best of five or best of seven games, depending on the competition.",
        ],
    },
}

FACTS = [
    "Table tennis became an Olympic sport at the Seoul 1988 Games.",
    "The ITTF was founded in 1926.",
    "The first World Table Tennis Championships were held in London in 1926.",
    "A standard table tennis game is played to 11 points, with a two-point winning margin required.",
    "The ball must be tossed at least 16 cm vertically when serving.",
    "In doubles, players on the same team must alternate their shots.",
    "The sport is played by people of all ages and skill levels around the world.",
    "Mixed doubles became an Olympic table tennis event at Tokyo 2020.",
]

def home_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Gabung Sekarang", url="https://wde.la/bu5tg")],
        [
            InlineKeyboardButton("📜 History", callback_data="section:history"),
            InlineKeyboardButton("👤 Players", callback_data="section:players"),
        ],
        [
            InlineKeyboardButton("🏆 Championships", callback_data="section:championships"),
            InlineKeyboardButton("📊 Records", callback_data="section:records"),
        ],
        [
            InlineKeyboardButton("📖 Rules & Knowledge", callback_data="section:rules"),
            InlineKeyboardButton("💡 Random Fact", callback_data="fact"),
        ],
    ])

def section_keyboard(section, page):
    pages = SECTIONS[section]["pages"]
    row = []
    if page > 0:
        row.append(InlineKeyboardButton("⬅️ Previous", callback_data=f"page:{section}:{page - 1}"))
    if page < len(pages) - 1:
        row.append(InlineKeyboardButton("Next ➡️", callback_data=f"page:{section}:{page + 1}"))
    rows = [row] if row else []
    rows.append([InlineKeyboardButton("🏠 Main Menu", callback_data="home")])
    return InlineKeyboardMarkup(rows)

WELCOME = (
    "👑 <b>BUAS55 PROMOTION 100%</b> 🔥\n\n"
    "🎁 Bonus Member 100%\n"
    "💰 Min Deposit 10RB\n"
    "💸 Min Withdraw 30RB\n"
    "⚡️ Deposit &amp; Withdraw Cepat\n"
    "🎮 Ratusan Game Menarik\n\n"
    "🚀 <b>Daftar &amp; Claim Sekarang!</b>"
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with open("de974561-e15e-47fb-9689-567ad79e05ed.jpeg", "rb") as photo:
        await update.effective_message.reply_photo(
            photo=photo,
            caption=WELCOME,
            parse_mode=ParseMode.HTML,
            reply_markup=home_keyboard(),
        )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = (
        "<b>How to use BUAS55</b>\n\n"
        "Use /start to open the main menu. Choose a category to browse "
        "table tennis history, players, championships, records or rules. "
        "You can also request a random fact from the menu.\n\n"
        "Use the navigation buttons to move between pages."
    )
    await update.effective_message.reply_text(message, parse_mode=ParseMode.HTML)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data or ""

    if data == "home":
        chat_id = query.message.chat_id
        await query.message.delete()
        with open("de974561-e15e-47fb-9689-567ad79e05ed.jpeg", "rb") as photo:
            await context.bot.send_photo(
                chat_id=chat_id,
                photo=photo,
                caption=WELCOME,
                parse_mode=ParseMode.HTML,
                reply_markup=home_keyboard(),
            )
        return

    if data == "fact":
        fact = random.choice(FACTS)
        await query.edit_message_text(
            f"💡 <b>Did you know?</b>\n\n{fact}",
            parse_mode=ParseMode.HTML,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 Another Fact", callback_data="fact")],
                [InlineKeyboardButton("🏠 Main Menu", callback_data="home")],
            ]),
        )
        return

    if data.startswith("section:"):
        section = data.split(":", 1)[1]
        page = 0
    elif data.startswith("page:"):
        _, section, page_text = data.split(":", 2)
        page = int(page_text)
    else:
        return

    if section not in SECTIONS:
        await query.edit_message_text("That section could not be found. Use /start to return to the menu.")
        return

    pages = SECTIONS[section]["pages"]
    page = max(0, min(page, len(pages) - 1))
    text = f"<b>{SECTIONS[section]['title']}</b>\n\n{pages[page]}\n\n<i>Page {page + 1} of {len(pages)}</i>"

    await query.edit_message_text(
        text,
        parse_mode=ParseMode.HTML,
        reply_markup=section_keyboard(section, page),
    )

def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN environment variable is missing.")

    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_handler))
    logger.info("%s is starting with polling.", BOT_NAME)
    application.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
