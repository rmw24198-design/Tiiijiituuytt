"""
Small compatibility helpers so the bot runs on old Pyrogram 1.x AND on Pyrofork / Pyrogram 2.x
(Pyrofork is needed for Premium emoji + coloured buttons).
"""
import inspect

from pyrogram import Client

try:  # Pyrofork / Pyrogram 2.x
    from pyrogram import enums
    MARKDOWN = enums.ParseMode.MARKDOWN
    NO_PARSE = enums.ParseMode.DISABLED
    _TYPING = enums.ChatAction.TYPING
except Exception:  # Pyrogram 1.x
    MARKDOWN = "markdown"
    NO_PARSE = None
    _TYPING = "typing"


def session_kwarg() -> str:
    """Name of the session argument of Client(): 'name' (2.x) or 'session_name' (1.x)."""
    try:
        params = inspect.signature(Client.__init__).parameters
        return "name" if "name" in params else "session_name"
    except Exception:
        return "session_name"


async def typing(message) -> None:
    """message.reply_chat_action('typing') that works on every Pyrogram version."""
    try:
        await message.reply_chat_action(_TYPING)
    except Exception:
        pass
