from pyrogram import filters as Filters
from pyrogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    Message,
    CallbackQuery,
)

from ..youtube import GoogleAuth
from ..config import Config
from ..auth_store import auth_filter
from ..translations import Messages as tr
from ..utubebot import UtubeBot
from ..compat import typing
from ..premium_emoji import btn, url_btn


def map_btns(pos):
    if pos == 1:
        button = [[btn("Next ➡️", "help+2", style="success")]]
    elif pos == len(tr.HELP_MSG) - 1:
        auth = GoogleAuth(Config.CLIENT_ID, Config.CLIENT_SECRET)
        url = auth.GetAuthUrl()
        button = [
            [btn("⬅️ Previous", f"help+{pos-1}", style="danger")],
            [url_btn("🔗 Login URL", url, "success")],
        ]
    else:
        button = [
            [
                btn("⬅️ Previous", f"help+{pos-1}", style="danger"),
                btn("Next ➡️", f"help+{pos+1}", style="success"),
            ],
        ]
    return button


# Premium users get the full help pages (Free users get their own /help in non-auth-user.py)
@UtubeBot.on_message(
    Filters.private
    & Filters.incoming
    & Filters.command("help")
    & auth_filter
)
async def _help(c: UtubeBot, m: Message):
    await typing(m)
    await m.reply_text(
        text=tr.HELP_MSG[1],
        reply_markup=InlineKeyboardMarkup(map_btns(1)),
    )


help_callback_filter = Filters.create(
    lambda _, __, query: query.data.startswith("help+")
)


@UtubeBot.on_callback_query(help_callback_filter)
async def help_answer(c: UtubeBot, q: CallbackQuery):
    pos = int(q.data.split("+")[1])
    await q.answer()
    await q.edit_message_text(
        text=tr.HELP_MSG[pos], reply_markup=InlineKeyboardMarkup(map_btns(pos))
    )
