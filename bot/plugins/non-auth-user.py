import logging
import random

from pyrogram import filters as Filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, Message

from ..utubebot import UtubeBot
from ..config import Config
from ..translations import Messages as tr
from ..auth_store import non_auth_filter
from ..plan_utils import free_start_caption
from ..premium_ui import free_buttons
from ..compat import typing


log = logging.getLogger(__name__)


def _free_buttons():
    return free_buttons()


# Free plan users: /start and /help show the welcome card.
# Free users can now also use /login and /upload (1 video / 24 hours), so their other
# messages (forwarded videos etc.) are no longer deleted.
@UtubeBot.on_message(
    Filters.private
    & Filters.incoming
    & non_auth_filter
    & Filters.command(["start", "help"])
)
async def _non_auth_usr_msg(c: UtubeBot, m: Message):
    await typing(m)
    await m.reply_photo(
        photo=random.choice(tr.IMAGE_LIST),
        caption=free_start_caption(m.from_user),
        reply_markup=_free_buttons(),
    )
