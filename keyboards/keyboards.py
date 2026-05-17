from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton
)
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
from locales import _
from config import LANGUAGES


def language_keyboard() -> InlineKeyboardMarkup:
    """Til tanlash klaviaturasi"""
    builder = InlineKeyboardBuilder()
    for code, name in LANGUAGES.items():
        builder.button(text=name, callback_data=f"lang:{code}")
    builder.adjust(1)
    return builder.as_markup()


def main_menu_keyboard(lang: str, is_admin: bool = False) -> ReplyKeyboardMarkup:
    """Asosiy menyu"""
    builder = ReplyKeyboardBuilder()
    builder.button(text=_(lang, "active_contests"))
    builder.button(text=_(lang, "change_language"))
    builder.button(text=_(lang, "help"))
    if is_admin:
        builder.button(text=_(lang, "admin_panel"))
    builder.adjust(1, 2, 1)
    return builder.as_markup(resize_keyboard=True)


def admin_panel_keyboard(lang: str, is_super: bool = False) -> ReplyKeyboardMarkup:
    """Admin panel klaviaturasi"""
    builder = ReplyKeyboardBuilder()
    builder.button(text=_(lang, "create_contest"))
    builder.button(text=_(lang, "manage_contests"))
    builder.button(text=_(lang, "auto_posts"))
    builder.button(text=_(lang, "broadcast"))
    if is_super:
        builder.button(text=_(lang, "admins_btn"))
    builder.button(text=_(lang, "statistics"))
    builder.button(text=_(lang, "main_menu"))
    if is_super:
        builder.adjust(1, 2, 2, 1, 1)
    else:
        builder.adjust(1, 2, 2, 1)
    return builder.as_markup(resize_keyboard=True)


def admins_keyboard(lang: str, admins: list, super_admin_ids: set) -> InlineKeyboardMarkup:
    """Adminlar ro'yxati"""
    builder = InlineKeyboardBuilder()
    for a in admins:
        name = a['full_name'] or f"ID:{a['user_id']}"
        username = f" (@{a['username']})" if a['username'] else ""
        builder.button(
            text=f"👤 {name}{username}",
            callback_data=f"admin_info:{a['user_id']}"
        )
        if a['user_id'] not in super_admin_ids:
            builder.button(
                text="🗑",
                callback_data=f"admin_remove:{a['user_id']}"
            )
        else:
            builder.button(text="⭐ Super", callback_data="admin_noop")
    builder.button(text=_(lang, "admin_add_btn"), callback_data="admin_add")
    builder.adjust(2)
    return builder.as_markup()


def broadcast_targets_keyboard(lang: str, channels: list,
                               selected_channels: set, send_to_users: bool) -> InlineKeyboardMarkup:
    """Broadcast manzillarini tanlash"""
    builder = InlineKeyboardBuilder()
    users_mark = "✅" if send_to_users else "☐"
    builder.button(
        text=f"{users_mark} {_(lang, 'broadcast_users_target')}",
        callback_data="bt_users"
    )
    for ch in channels:
        mark = "✅" if ch['channel_id'] in selected_channels else "☐"
        name = ch['channel_title'] or f"ID:{ch['channel_id']}"
        builder.button(
            text=f"{mark} {name}",
            callback_data=f"bt_ch:{ch['channel_id']}"
        )
    builder.button(text=_(lang, "broadcast_send_btn"), callback_data="bt_send")
    builder.button(text=_(lang, "cancel"), callback_data="bt_cancel")
    builder.adjust(1)
    return builder.as_markup()




def cancel_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Bekor qilish tugmasi"""
    builder = ReplyKeyboardBuilder()
    builder.button(text=_(lang, "cancel"))
    return builder.as_markup(resize_keyboard=True)


def yes_no_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """Ha / Yo'q klaviaturasi"""
    builder = ReplyKeyboardBuilder()
    builder.button(text=_(lang, "yes"))
    builder.button(text=_(lang, "no"))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


def skip_cancel_keyboard(lang: str) -> ReplyKeyboardMarkup:
    """O'tkazish + bekor qilish"""
    builder = ReplyKeyboardBuilder()
    builder.button(text=_(lang, "skip"))
    builder.button(text=_(lang, "cancel"))
    builder.adjust(2)
    return builder.as_markup(resize_keyboard=True)


def join_contest_keyboard(lang: str, contest_id: int,
                          bot_username: str = None, contest_title: str = "") -> InlineKeyboardMarkup:
    """Konkursda qatnashish tugmasi"""
    from urllib.parse import quote
    builder = InlineKeyboardBuilder()
    builder.button(text=_(lang, "join_contest"), callback_data=f"join:{contest_id}")
    if bot_username:
        deep_link = f"https://t.me/{bot_username}?start=contest_{contest_id}"
        share_text = quote(f"🎉 {contest_title}\n\nKonkursda qatnashing!" if contest_title else "🎉 Konkursda qatnashing!")
        share_url = f"https://t.me/share/url?url={quote(deep_link)}&text={share_text}"
        builder.button(text=_(lang, "share_btn"), url=share_url)
    builder.adjust(2 if bot_username else 1)
    return builder.as_markup()


def channel_contest_keyboard(lang: str, contest_id: int, bot_username: str) -> InlineKeyboardMarkup:
    """Kanal uchun konkursga qatnashish tugmasi (URL button)"""
    builder = InlineKeyboardBuilder()
    builder.button(
        text=_(lang, "join_contest"),
        url=f"https://t.me/{bot_username}?start=contest_{contest_id}"
    )
    return builder.as_markup()


def check_subscription_keyboard(lang: str, contest_id: int, channels: list) -> InlineKeyboardMarkup:
    """Obunani tekshirish klaviaturasi"""
    builder = InlineKeyboardBuilder()
    for ch in channels:
        link = ch['channel_link'] or (f"https://t.me/{ch['channel_username']}" 
                                       if ch['channel_username'] else "")
        if link:
            builder.button(text=f"📢 {ch['channel_title']}", url=link)
    builder.button(text=_(lang, "check_subscription"), callback_data=f"check:{contest_id}")
    builder.adjust(1)
    return builder.as_markup()


def contests_list_keyboard(lang: str, contests: list, prefix: str = "contest") -> InlineKeyboardMarkup:
    """Konkurslar ro'yxati"""
    builder = InlineKeyboardBuilder()
    for c in contests:
        status_emoji = {
            'draft': '📝', 'active': '🟢', 
            'finished': '🔴', 'cancelled': '⚫️'
        }.get(c['status'], '❔')
        builder.button(
            text=f"{status_emoji} #{c['id']} {c['title'][:30]}",
            callback_data=f"{prefix}:{c['id']}"
        )
    builder.adjust(1)
    return builder.as_markup()


def edit_contest_keyboard(lang: str, contest_id: int) -> InlineKeyboardMarkup:
    """Tahrirlash maydonlarini tanlash"""
    builder = InlineKeyboardBuilder()
    fields = [
        ("edit_field_title", "title"),
        ("edit_field_description", "description"),
        ("edit_field_prizes", "prizes"),
        ("edit_field_winners_count", "winners_count"),
        ("edit_field_end_date", "end_date"),
        ("edit_field_banner", "banner_photo"),
    ]
    for key, field in fields:
        builder.button(text=_(lang, key), callback_data=f"cedit_field:{contest_id}:{field}")
    builder.button(text=_(lang, "back"), callback_data=f"mc:{contest_id}")
    builder.adjust(2, 2, 2, 1)
    return builder.as_markup()


def manage_contest_keyboard(lang: str, contest_id: int, status: str) -> InlineKeyboardMarkup:
    """Konkursni boshqarish"""
    builder = InlineKeyboardBuilder()
    if status == 'draft':
        builder.button(
            text=_(lang, "manage_buttons_start"),
            callback_data=f"cstart:{contest_id}"
        )
    if status in ('draft', 'active'):
        builder.button(
            text=_(lang, "edit_contest"),
            callback_data=f"cedit:{contest_id}"
        )
    if status == 'active':
        builder.button(
            text=_(lang, "manage_buttons_winners"),
            callback_data=f"cwinners:{contest_id}"
        )
        builder.button(
            text=_(lang, "manage_buttons_announce"),
            callback_data=f"cannounce:{contest_id}"
        )
        builder.button(
            text=_(lang, "manage_buttons_finish"),
            callback_data=f"cfinish:{contest_id}"
        )
    builder.button(
        text=_(lang, "manage_buttons_participants"),
        callback_data=f"cparts:{contest_id}"
    )
    builder.button(
        text=_(lang, "contest_stats_btn"),
        callback_data=f"cstats:{contest_id}"
    )
    builder.button(
        text=_(lang, "export_btn"),
        callback_data=f"cexport:{contest_id}"
    )
    if status in ('draft', 'cancelled', 'finished'):
        builder.button(
            text=_(lang, "manage_buttons_delete"),
            callback_data=f"cdelete:{contest_id}"
        )
    builder.adjust(1)
    return builder.as_markup()


def auto_posts_keyboard(lang: str, posts: list) -> InlineKeyboardMarkup:
    """Avtomatik postlar ro'yxati"""
    builder = InlineKeyboardBuilder()
    for post in posts:
        status = "🟢" if post['is_active'] else "🔴"
        preview = (post['text'] or "📎 Media")[:20]
        builder.button(
            text=f"{status} {post['schedule_time']} — {preview}",
            callback_data=f"post:{post['id']}"
        )
    builder.button(text=_(lang, "auto_post_add"), callback_data="post_add")
    builder.adjust(1)
    return builder.as_markup()


def post_manage_keyboard(lang: str, post_id: int, is_active: bool) -> InlineKeyboardMarkup:
    """Post boshqarish"""
    builder = InlineKeyboardBuilder()
    if is_active:
        builder.button(text="⏸ To'xtatish", callback_data=f"post_toggle:{post_id}:0")
    else:
        builder.button(text="▶️ Faollashtirish", callback_data=f"post_toggle:{post_id}:1")
    builder.button(text="🗑 O'chirish", callback_data=f"post_del:{post_id}")
    builder.button(text=_(lang, "back"), callback_data="post_list")
    builder.adjust(2, 1)
    return builder.as_markup()


def confirm_delete_keyboard(lang: str, contest_id: int) -> InlineKeyboardMarkup:
    """O'chirishni tasdiqlash"""
    builder = InlineKeyboardBuilder()
    builder.button(text=_(lang, "yes"), callback_data=f"cdel_yes:{contest_id}")
    builder.button(text=_(lang, "no"), callback_data=f"cdel_no:{contest_id}")
    builder.adjust(2)
    return builder.as_markup()
