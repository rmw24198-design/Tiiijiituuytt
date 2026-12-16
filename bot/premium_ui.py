"""
Premium buttons shared by every plan / premium screen of the TG to YT Uploader bot.
"""
from pyrogram.types import InlineKeyboardMarkup

from .config import Config
from .premium_emoji import btn, url_btn

BUY_LABEL = "Buy Premium Subscription 🗿"
CONTACT_LABEL = "💼 Contact BusinessID"


def buy_button():
    """Green button -> payment bot, TG to YT Uploader Bot cart opens directly."""
    return url_btn(BUY_LABEL, Config.BUY_PREMIUM_URL, "success")


def contact_button():
    return url_btn(CONTACT_LABEL, Config.BUSINESS_ID_URL, "primary")


def premium_markup(second_text="⬅️ Back to My Plan", second_data="myplan_back_btn") -> InlineKeyboardMarkup:
    """3 buttons: Buy Premium Subscription / Back / Contact BusinessID."""
    return InlineKeyboardMarkup([
        [buy_button()],
        [btn(second_text, second_data, style="danger")],
        [contact_button()],
    ])


def free_buttons() -> InlineKeyboardMarkup:
    """Buttons for free users (welcome card, limit reached)."""
    return InlineKeyboardMarkup([
        [buy_button()],
        [btn("💎 View Premium Plans", "premium_plans_btn", style="primary")],
        [url_btn("📞 Contact Admin", Config.ADMIN_CONTACT_URL, "success")],
    ])
