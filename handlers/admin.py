from aiogram import Router, F
from aiogram.utils.text_decorations import html_decoration as hd
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext

from database import db
from locales import _, LOCALES
from keyboards.keyboards import (
    admin_panel_keyboard, main_menu_keyboard, cancel_keyboard,
    skip_cancel_keyboard, yes_no_keyboard, contests_list_keyboard,
    manage_contest_keyboard, confirm_delete_keyboard,
    channel_contest_keyboard, auto_posts_keyboard, post_manage_keyboard,
    broadcast_targets_keyboard, edit_contest_keyboard, admins_keyboard
)
from config import ADMIN_IDS
from states import CreateContest, AnnounceTime, ScheduledPost, Broadcast, EditContest, AddAdmin
from utils import parse_datetime, format_datetime, select_random_winners, resolve_channel

router = Router()

_admin_cache: set = set()


async def reload_admin_cache():
    global _admin_cache
    admins = await db.get_admins()
    _admin_cache = {a['user_id'] for a in admins}


def is_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS or user_id in _admin_cache


def is_super_admin(user_id: int) -> bool:
    return user_id in ADMIN_IDS


# ========== Admin panel ==========
@router.message(Command("admin"))
async def cmd_admin(message: Message):
    lang = await db.get_user_language(message.from_user.id)
    if not is_admin(message.from_user.id):
        await message.answer(_(lang, "not_admin"))
        return
    await message.answer(
        _(lang, "admin_panel"),
        reply_markup=admin_panel_keyboard(lang, is_super_admin(message.from_user.id)),
        parse_mode="HTML"
    )


@router.message(lambda m: is_admin(m.from_user.id) and any(
    m.text == LOCALES[l]["admin_panel"] for l in LOCALES))
async def admin_panel_btn(message: Message):
    lang = await db.get_user_language(message.from_user.id)
    await message.answer(
        _(lang, "admin_panel"),
        reply_markup=admin_panel_keyboard(lang, is_super_admin(message.from_user.id)),
        parse_mode="HTML"
    )


# ========== Konkurs yaratish (FSM) ==========
@router.message(lambda m: is_admin(m.from_user.id) and any(
    m.text == LOCALES[l]["create_contest"] for l in LOCALES))
async def start_create_contest(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    await state.set_state(CreateContest.title)
    await message.answer(_(lang, "enter_title"), reply_markup=cancel_keyboard(lang))


@router.message(F.text.in_([LOCALES[l]["cancel"] for l in LOCALES]))
async def cancel_any(message: Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state is None:
        return
    await state.clear()
    lang = await db.get_user_language(message.from_user.id)
    await message.answer(
        _(lang, "cancelled"),
        reply_markup=admin_panel_keyboard(lang, is_super_admin(message.from_user.id)) if is_admin(message.from_user.id) 
                     else main_menu_keyboard(lang, False)
    )


@router.message(CreateContest.title)
async def contest_title(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    await state.update_data(title=message.text)
    await state.set_state(CreateContest.description)
    await message.answer(_(lang, "enter_description"), reply_markup=cancel_keyboard(lang))


@router.message(CreateContest.description)
async def contest_description(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    await state.update_data(description=message.text)
    await state.set_state(CreateContest.prizes)
    await message.answer(_(lang, "enter_prizes"), reply_markup=cancel_keyboard(lang))


@router.message(CreateContest.prizes)
async def contest_prizes(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    await state.update_data(prizes=message.text)
    await state.set_state(CreateContest.winners_count)
    await message.answer(_(lang, "enter_winners_count"), reply_markup=cancel_keyboard(lang))


@router.message(CreateContest.winners_count)
async def contest_winners_count(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    if not message.text.isdigit() or int(message.text) < 1:
        await message.answer(_(lang, "invalid_number"))
        return
    await state.update_data(winners_count=int(message.text))
    await state.set_state(CreateContest.max_participants)
    await message.answer(
        _(lang, "enter_max_participants"),
        reply_markup=skip_cancel_keyboard(lang)
    )


@router.message(CreateContest.max_participants)
async def contest_max_participants(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    text = message.text.strip()

    # Skip tekshirish
    if text in [LOCALES[l]["skip"] for l in LOCALES]:
        await state.update_data(max_participants=None)
    elif text.isdigit() and int(text) > 0:
        await state.update_data(max_participants=int(text))
    else:
        await message.answer(_(lang, "invalid_number"))
        return

    await state.set_state(CreateContest.start_date)
    await message.answer(_(lang, "enter_start_date"), reply_markup=cancel_keyboard(lang))


@router.message(CreateContest.start_date)
async def contest_start_date(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    dt = parse_datetime(message.text)
    if not dt:
        await message.answer(_(lang, "invalid_date"))
        return
    await state.update_data(start_date=dt)
    await state.set_state(CreateContest.end_date)
    await message.answer(_(lang, "enter_end_date"), reply_markup=cancel_keyboard(lang))


@router.message(CreateContest.end_date)
async def contest_end_date(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    dt = parse_datetime(message.text)
    if not dt:
        await message.answer(_(lang, "invalid_date"))
        return
    await state.update_data(end_date=dt)
    await state.set_state(CreateContest.banner_photo)
    await message.answer(_(lang, "enter_banner_photo"), reply_markup=skip_cancel_keyboard(lang))


@router.message(CreateContest.banner_photo)
async def contest_banner_photo(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    skip_texts = [LOCALES[l]["skip"] for l in LOCALES]

    if message.photo:
        banner_photo = message.photo[-1].file_id
    elif message.text in skip_texts:
        banner_photo = None
    else:
        await message.answer(_(lang, "enter_banner_photo"), reply_markup=skip_cancel_keyboard(lang))
        return

    await state.update_data(banner_photo=banner_photo, channels=[])
    await state.set_state(CreateContest.reaction_required)
    await message.answer(
        _(lang, "ask_reaction_required"),
        reply_markup=yes_no_keyboard(lang)
    )


@router.message(CreateContest.reaction_required)
async def contest_reaction_required(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    yes_texts = [LOCALES[l]["yes"] for l in LOCALES]
    no_texts = [LOCALES[l]["no"] for l in LOCALES]

    if message.text in yes_texts:
        await state.update_data(reaction_required=True)
        await state.set_state(CreateContest.channels)
        await message.answer(
            _(lang, "add_channels"),
            reply_markup=ReplyKeyboardRemove(),
            parse_mode="HTML"
        )
    elif message.text in no_texts:
        await state.update_data(reaction_required=False, reaction_emoji=None)
        await state.set_state(CreateContest.channels)
        await message.answer(
            _(lang, "add_channels"),
            reply_markup=ReplyKeyboardRemove(),
            parse_mode="HTML"
        )
    else:
        await message.answer(_(lang, "ask_reaction_required"), reply_markup=yes_no_keyboard(lang))



@router.message(CreateContest.channels, Command("done"))
async def contest_channels_done(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    data = await state.get_data()

    # Konkursni yaratish
    contest_id = await db.create_contest(
        title=data['title'],
        description=data['description'],
        prizes=data['prizes'],
        winners_count=data['winners_count'],
        max_participants=data.get('max_participants'),
        start_date=data['start_date'],
        end_date=data['end_date'],
        created_by=message.from_user.id,
        banner_photo=data.get('banner_photo'),
        reaction_required=data.get('reaction_required', False),
    )

    # Kanallarni qo'shish
    for ch in data.get('channels', []):
        await db.add_channel(
            contest_id, ch['id'], ch['username'], ch['title'], ch['link']
        )

    await state.clear()
    await message.answer(
        _(lang, "contest_created", id=contest_id, title=data['title']),
        reply_markup=admin_panel_keyboard(lang, is_super_admin(message.from_user.id)),
        parse_mode="HTML"
    )


@router.message(CreateContest.channels)
async def contest_add_channel(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    try:
        ch = await resolve_channel(message.bot, message.text)
        data = await state.get_data()
        channels = data.get('channels', [])
        # Takror emasmi?
        if not any(c['id'] == ch['id'] for c in channels):
            channels.append(ch)
        await state.update_data(channels=channels)
        await message.answer(_(lang, "channel_added", title=ch['title']))
    except Exception as e:
        await message.answer(f"{_(lang, 'channel_error')}\n\n<i>{hd.quote(str(e))}</i>", parse_mode="HTML")


# ========== Konkurslarni boshqarish ==========
@router.message(lambda m: is_admin(m.from_user.id) and any(
    m.text == LOCALES[l]["manage_contests"] for l in LOCALES))
async def manage_contests(message: Message):
    lang = await db.get_user_language(message.from_user.id)
    contests = await db.get_all_contests()
    if not contests:
        await message.answer(_(lang, "no_active_contests"))
        return
    await message.answer(
        _(lang, "select_contest"),
        reply_markup=contests_list_keyboard(lang, contests, prefix="mc")
    )


@router.callback_query(F.data.startswith("mc:"))
async def manage_contest_detail(callback: CallbackQuery):
    contest_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    contest = await db.get_contest(contest_id)
    if not contest:
        await callback.answer("Not found", show_alert=True)
        return

    participants = await db.get_participants_count(contest_id)
    max_part = f" / {contest['max_participants']}" if contest['max_participants'] else ""

    from utils import format_status
    text = (
        f"<b>#{contest['id']} — {contest['title']}</b>\n\n"
        f"📝 {contest['description'] or '—'}\n\n"
        f"🎁 <b>{contest['prizes'] or '—'}</b>\n\n"
        f"🏆 G'oliblar: {contest['winners_count']}\n"
        f"👥 Ishtirokchilar: {participants}{max_part}\n"
        f"📅 {format_datetime(contest['start_date'])} → {format_datetime(contest['end_date'])}\n"
        f"📊 {format_status(contest['status'], lang)}"
    )

    await callback.message.edit_text(
        text,
        reply_markup=manage_contest_keyboard(lang, contest_id, contest['status']),
        parse_mode="HTML"
    )
    await callback.answer()


# ========== Konkursni boshlash ==========
@router.callback_query(F.data.startswith("cstart:"))
async def start_contest_cb(callback: CallbackQuery):
    contest_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    contest = await db.get_contest(contest_id)
    if not contest:
        await callback.answer("Not found", show_alert=True)
        return
    if contest['status'] != 'draft':
        await callback.answer(_(lang, "already_started"), show_alert=True)
        return
    await db.update_contest_status(contest_id, 'active')
    await callback.answer(_(lang, "contest_started", id=contest_id), show_alert=True)

    # Kanallarga banner yuborish
    await send_contest_banner(callback.bot, contest)

    await manage_contest_detail(callback)


async def send_contest_banner(bot, contest):
    """Bot admin bo'lgan barcha kanallarga banner xabar yuboradi"""
    from utils import format_datetime
    contest_id = contest['id']
    channels = await db.get_bot_channels()
    if not channels:
        return

    bot_info = await bot.get_me()
    bot_username = bot_info.username

    participants_count = await db.get_participants_count(contest_id)
    max_part = f" / {contest['max_participants']}" if contest['max_participants'] else ""

    text = (
        f"🎉 <b>{contest['title']}</b>\n\n"
        f"📝 {contest['description'] or '—'}\n\n"
        f"🎁 <b>Sovrinlar:</b>\n{contest['prizes'] or '—'}\n\n"
        f"🏆 <b>G'oliblar soni:</b> {contest['winners_count']}\n"
        f"👥 <b>Ishtirokchilar:</b> {participants_count}{max_part}\n"
        f"📅 <b>Boshlanish:</b> {format_datetime(contest['start_date'])}\n"
        f"📅 <b>Tugash:</b> {format_datetime(contest['end_date'])}"
    )

    kb = channel_contest_keyboard('uz', contest_id, bot_username)
    banner_photo = contest['banner_photo']

    for channel in channels:
        try:
            if banner_photo:
                msg = await bot.send_photo(
                    chat_id=channel['channel_id'],
                    photo=banner_photo,
                    caption=text,
                    reply_markup=kb,
                    parse_mode="HTML"
                )
            else:
                msg = await bot.send_message(
                    chat_id=channel['channel_id'],
                    text=text,
                    reply_markup=kb,
                    parse_mode="HTML"
                )
            await db.save_contest_banner(contest_id, channel['channel_id'], msg.message_id)
        except Exception:
            pass


# ========== Kunlik eslatma vaqtini belgilash ==========
@router.callback_query(F.data.startswith("cannounce:"))
async def set_announce_time_cb(callback: CallbackQuery, state: FSMContext):
    contest_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    await state.set_state(AnnounceTime.waiting_time)
    await state.update_data(contest_id=contest_id)
    await callback.message.answer(_(lang, "enter_announce_time"), reply_markup=cancel_keyboard(lang))
    await callback.answer()


@router.message(AnnounceTime.waiting_time)
async def process_announce_time(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    time_str = message.text.strip()

    import re
    if not re.match(r'^\d{2}:\d{2}$', time_str):
        await message.answer(_(lang, "announce_time_invalid"))
        return

    hour, minute = time_str.split(":")
    if not (0 <= int(hour) <= 23 and 0 <= int(minute) <= 59):
        await message.answer(_(lang, "announce_time_invalid"))
        return

    data = await state.get_data()
    contest_id = data['contest_id']
    await db.set_daily_announce_time(contest_id, time_str)
    await state.clear()
    await message.answer(
        _(lang, "announce_time_set", time=time_str),
        reply_markup=admin_panel_keyboard(lang, is_super_admin(message.from_user.id))
    )


# ========== Konkursni tahrirlash ==========
@router.callback_query(F.data.startswith("cedit:"))
async def edit_contest_cb(callback: CallbackQuery, state: FSMContext):
    contest_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    await callback.message.edit_text(
        _(lang, "edit_choose_field"),
        reply_markup=edit_contest_keyboard(lang, contest_id)
    )
    await callback.answer()


EDIT_FIELD_PROMPTS = {
    'title': 'edit_enter_title',
    'description': 'edit_enter_description',
    'prizes': 'edit_enter_prizes',
    'winners_count': 'edit_enter_winners_count',
    'end_date': 'edit_enter_end_date',
    'banner_photo': 'edit_enter_banner',
}


@router.callback_query(F.data.startswith("cedit_field:"))
async def edit_field_cb(callback: CallbackQuery, state: FSMContext):
    parts = callback.data.split(":")
    contest_id, field = int(parts[1]), parts[2]
    lang = await db.get_user_language(callback.from_user.id)

    prompt_key = EDIT_FIELD_PROMPTS.get(field)
    if not prompt_key:
        await callback.answer("❌", show_alert=True)
        return

    await state.set_state(EditContest.waiting_value)
    await state.update_data(contest_id=contest_id, field=field)

    kb = skip_cancel_keyboard(lang) if field == 'banner_photo' else cancel_keyboard(lang)
    await callback.message.answer(_(lang, prompt_key), reply_markup=kb)
    await callback.answer()


@router.message(EditContest.waiting_value)
async def edit_value_received(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    data = await state.get_data()
    contest_id = data['contest_id']
    field = data['field']
    skip_texts = [LOCALES[l]["skip"] for l in LOCALES]

    if field == 'winners_count':
        if not message.text or not message.text.isdigit() or int(message.text) < 1:
            await message.answer(_(lang, "invalid_number"))
            return
        value = int(message.text)

    elif field == 'end_date':
        dt = parse_datetime(message.text or "")
        if not dt:
            await message.answer(_(lang, "invalid_date"))
            return
        value = dt

    elif field == 'banner_photo':
        if message.photo:
            value = message.photo[-1].file_id
        elif message.text in skip_texts:
            value = None
        else:
            await message.answer(_(lang, "edit_enter_banner"), reply_markup=skip_cancel_keyboard(lang))
            return

    else:
        if not message.text:
            await message.answer(_(lang, "invalid_number"))
            return
        value = message.text

    await db.update_contest_field(contest_id, field, value)
    await state.clear()
    await message.answer(_(lang, "edit_saved"), reply_markup=admin_panel_keyboard(lang, is_super_admin(message.from_user.id)))


# ========== Tugatish ==========
@router.callback_query(F.data.startswith("cfinish:"))
async def finish_contest_cb(callback: CallbackQuery):
    contest_id = int(callback.data.split(":")[1])
    await db.update_contest_status(contest_id, 'finished')
    await callback.answer("✅", show_alert=False)
    await manage_contest_detail(callback)


# ========== G'oliblarni aniqlash ==========
@router.callback_query(F.data.startswith("cwinners:"))
async def pick_winners_cb(callback: CallbackQuery):
    contest_id = int(callback.data.split(":")[1])
    await pick_and_announce_winners(callback.bot, contest_id, callback.from_user.id)
    await callback.answer("✅")


async def pick_and_announce_winners(bot, contest_id: int, admin_id: int):
    """G'oliblarni tanlab e'lon qiladi"""
    lang = await db.get_user_language(admin_id)
    contest = await db.get_contest(contest_id)
    if not contest:
        return

    participants = await db.get_participants(contest_id)
    if not participants:
        await bot.send_message(admin_id, _(lang, "no_participants"))
        return

    # Reaksiya tekshiruvi
    if contest.get('reaction_required'):
        reacted = set(await db.get_reaction_users(contest_id))
        participants = [uid for uid in participants if uid in reacted]
        if not participants:
            await bot.send_message(admin_id, _(lang, "no_participants"))
            return

    winners = select_random_winners(participants, contest['winners_count'])

    # Eski g'oliblarni tozalash (agar qayta aniqlansa)
    await db.clear_winners(contest_id)

    winner_lines = []
    for i, user_id in enumerate(winners, start=1):
        await db.add_winner(contest_id, user_id, i)
        user = await db.get_user(user_id)
        if user and user['username']:
            line = _(lang, "winner_line",
                     position=i, name=user['full_name'] or "—",
                     username=user['username'], user_id=user_id)
        else:
            line = _(lang, "winner_no_username",
                     position=i,
                     name=(user['full_name'] if user else "—"),
                     user_id=user_id)
        winner_lines.append(line)

    winners_text = "\n".join(winner_lines)

    # Adminga xabar
    await bot.send_message(
        admin_id,
        _(lang, "winners_selected", winners=winners_text),
        parse_mode="HTML"
    )

    # Statusni 'finished' qilamiz
    await db.update_contest_status(contest_id, 'finished')

    # Admin kontakt linkini tayyorlash
    admin_user = await db.get_user(admin_id)
    if admin_user and admin_user['username']:
        admin_contact = f"<a href='https://t.me/{admin_user['username']}'>@{admin_user['username']}</a>"
    else:
        admin_contact = f"<a href='tg://user?id={admin_id}'>Admin</a>"

    # Har bir g'olibga o'z o'rni bilan xabar
    winner_set = set(winners)
    for i, user_id in enumerate(winners, start=1):
        try:
            user_lang = await db.get_user_language(user_id)
            await bot.send_message(
                user_id,
                _(user_lang, "you_are_winner",
                  position=i,
                  title=contest['title'],
                  admin_contact=admin_contact),
                parse_mode="HTML"
            )
        except Exception:
            pass

    # Yutqazganlarga tasalli xabari
    all_participants = await db.get_participants(contest_id)
    for user_id in all_participants:
        if user_id in winner_set:
            continue
        try:
            user_lang = await db.get_user_language(user_id)
            await bot.send_message(
                user_id,
                _(user_lang, "you_lost", title=contest['title']),
                parse_mode="HTML"
            )
        except Exception:
            pass


# ========== /winner buyrug'i ==========
@router.message(Command("winner"))
async def cmd_winner(message: Message):
    lang = await db.get_user_language(message.from_user.id)
    if not is_admin(message.from_user.id):
        await message.answer(_(lang, "not_admin"))
        return

    args = message.text.split()
    if len(args) < 2 or not args[1].isdigit():
        await message.answer(_(lang, "winner_command_usage"))
        return

    contest_id = int(args[1])
    await pick_and_announce_winners(message.bot, contest_id, message.from_user.id)


# ========== Konkurs statistikasi ==========
@router.callback_query(F.data.startswith("cstats:"))
async def contest_stats_cb(callback: CallbackQuery):
    contest_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    contest = await db.get_contest(contest_id)
    if not contest:
        await callback.answer("Not found", show_alert=True)
        return

    stats = await db.get_contest_stats(contest_id)

    from utils import format_status, format_datetime
    from datetime import datetime

    # Vaqt ma'lumoti
    now = datetime.now()
    if contest['status'] == 'active' and contest['end_date'] and contest['end_date'] > now:
        delta = contest['end_date'] - now
        total_minutes = int(delta.total_seconds() / 60)
        hours, minutes = divmod(total_minutes, 60)
        time_info = _(lang, "stats_time_left", hours=hours, minutes=minutes)
    elif contest['finished_at']:
        time_info = _(lang, "stats_finished_at",
                      date=format_datetime(contest['finished_at']))
    else:
        time_info = ""

    # Kunlik grafik
    if stats['daily']:
        max_cnt = max(row['cnt'] for row in stats['daily'])
        bar_len = 10
        lines = []
        for row in stats['daily']:
            filled = int(row['cnt'] / max_cnt * bar_len) if max_cnt else 0
            bar = "█" * filled + "░" * (bar_len - filled)
            lines.append(f"{row['day'].strftime('%m-%d')} {bar} {row['cnt']}")
        daily_text = "\n".join(lines)
    else:
        daily_text = _(lang, "stats_no_daily")

    text = _(lang, "contest_stats",
             title=contest['title'],
             participants=stats['participants'],
             reactions=stats['reactions'],
             winners=stats['winners'],
             status=format_status(contest['status'], lang),
             end_date=format_datetime(contest['end_date']),
             time_info=time_info,
             daily=daily_text)

    await callback.message.answer(text, parse_mode="HTML")
    await callback.answer()


# ========== CSV Eksport ==========
@router.callback_query(F.data.startswith("cexport:"))
async def export_participants_cb(callback: CallbackQuery):
    import csv
    import io
    from aiogram.types import BufferedInputFile

    contest_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    contest = await db.get_contest(contest_id)
    if not contest:
        await callback.answer("Not found", show_alert=True)
        return

    rows = await db.get_participants_detailed(contest_id)
    if not rows:
        await callback.answer(_(lang, "export_empty"), show_alert=True)
        return

    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["user_id", "full_name", "username", "joined_at"])
    for r in rows:
        writer.writerow([
            r['user_id'],
            r['full_name'] or "",
            f"@{r['username']}" if r['username'] else "",
            r['joined_at'].strftime("%Y-%m-%d %H:%M") if r['joined_at'] else "",
        ])

    file_bytes = buf.getvalue().encode("utf-8-sig")
    filename = f"contest_{contest_id}_participants.csv"

    await callback.message.answer_document(
        document=BufferedInputFile(file_bytes, filename=filename),
        caption=_(lang, "export_caption", title=contest['title'], count=len(rows)),
        parse_mode="HTML"
    )
    await callback.answer()


# ========== Ishtirokchilar ==========
@router.callback_query(F.data.startswith("cparts:"))
async def show_participants(callback: CallbackQuery):
    contest_id = int(callback.data.split(":")[1])
    count = await db.get_participants_count(contest_id)
    await callback.answer(f"👥 Ishtirokchilar: {count}", show_alert=True)


# ========== O'chirish ==========
@router.callback_query(F.data.startswith("cdelete:"))
async def confirm_delete(callback: CallbackQuery):
    contest_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    await callback.message.edit_text(
        _(lang, "confirm_delete"),
        reply_markup=confirm_delete_keyboard(lang, contest_id)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("cdel_yes:"))
async def delete_yes(callback: CallbackQuery):
    contest_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    await db.delete_contest(contest_id)
    await callback.message.edit_text(_(lang, "deleted"))
    await callback.answer()


@router.callback_query(F.data.startswith("cdel_no:"))
async def delete_no(callback: CallbackQuery):
    await manage_contest_detail(callback)


# ========== Avtomatik postlar ==========
@router.message(lambda m: is_admin(m.from_user.id) and any(
    m.text == LOCALES[l]["auto_posts"] for l in LOCALES))
async def auto_posts_menu(message: Message):
    lang = await db.get_user_language(message.from_user.id)
    posts = await db.get_scheduled_posts(message.from_user.id)
    if not posts:
        await message.answer(
            _(lang, "auto_post_empty"),
            reply_markup=auto_posts_keyboard(lang, [])
        )
    else:
        await message.answer(
            f"📅 <b>Avtomatik postlar</b> ({len(posts)} ta):",
            reply_markup=auto_posts_keyboard(lang, posts),
            parse_mode="HTML"
        )


@router.callback_query(F.data == "post_add")
async def post_add_start(callback: CallbackQuery, state: FSMContext):
    lang = await db.get_user_language(callback.from_user.id)
    await state.set_state(ScheduledPost.waiting_content)
    await callback.message.answer(_(lang, "auto_post_send_content"), reply_markup=cancel_keyboard(lang))
    await callback.answer()


@router.message(ScheduledPost.waiting_content)
async def post_content_received(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)

    if message.photo:
        msg_type = "photo"
        file_id = message.photo[-1].file_id
        text = message.caption or ""
    elif message.video:
        msg_type = "video"
        file_id = message.video.file_id
        text = message.caption or ""
    elif message.text:
        msg_type = "text"
        file_id = None
        text = message.text
    else:
        await message.answer("❌ Faqat matn, rasm yoki video yuboring.")
        return

    await state.update_data(msg_type=msg_type, file_id=file_id, text=text)
    await state.set_state(ScheduledPost.waiting_time)
    await message.answer(_(lang, "auto_post_send_time"))


@router.message(ScheduledPost.waiting_time)
async def post_time_received(message: Message, state: FSMContext):
    import re
    lang = await db.get_user_language(message.from_user.id)
    time_str = message.text.strip()

    if not re.match(r'^\d{2}:\d{2}$', time_str):
        await message.answer(_(lang, "auto_post_invalid_time"))
        return

    hour, minute = time_str.split(":")
    if not (0 <= int(hour) <= 23 and 0 <= int(minute) <= 59):
        await message.answer(_(lang, "auto_post_invalid_time"))
        return

    data = await state.get_data()
    await db.add_scheduled_post(
        message_type=data['msg_type'],
        text=data.get('text'),
        file_id=data.get('file_id'),
        schedule_time=time_str,
        created_by=message.from_user.id
    )
    await state.clear()
    await message.answer(
        _(lang, "auto_post_saved", time=time_str),
        reply_markup=admin_panel_keyboard(lang, is_super_admin(message.from_user.id))
    )


@router.callback_query(F.data == "post_list")
async def post_list_cb(callback: CallbackQuery):
    lang = await db.get_user_language(callback.from_user.id)
    posts = await db.get_scheduled_posts(callback.from_user.id)
    await callback.message.edit_reply_markup(reply_markup=auto_posts_keyboard(lang, posts))
    await callback.answer()


@router.callback_query(F.data.startswith("post:"))
async def post_detail(callback: CallbackQuery):
    post_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    posts = await db.get_scheduled_posts(callback.from_user.id)
    post = next((p for p in posts if p['id'] == post_id), None)
    if not post:
        await callback.answer("Topilmadi", show_alert=True)
        return
    status = _(lang, "auto_post_active") if post['is_active'] else _(lang, "auto_post_inactive")
    preview = (post['text'] or "📎 Media")[:50]
    text = _(lang, "auto_post_item",
             id=post['id'], time=post['schedule_time'],
             status=status, preview=preview)
    await callback.message.answer(text, reply_markup=post_manage_keyboard(lang, post_id, post['is_active']))
    await callback.answer()


@router.callback_query(F.data.startswith("post_toggle:"))
async def post_toggle(callback: CallbackQuery):
    parts = callback.data.split(":")
    post_id = int(parts[1])
    is_active = bool(int(parts[2]))
    await db.toggle_scheduled_post(post_id, is_active)
    lang = await db.get_user_language(callback.from_user.id)
    posts = await db.get_scheduled_posts(callback.from_user.id)
    post = next((p for p in posts if p['id'] == post_id), None)
    if post:
        await callback.message.edit_reply_markup(
            reply_markup=post_manage_keyboard(lang, post_id, is_active)
        )
    await callback.answer("✅")


@router.callback_query(F.data.startswith("post_del:"))
async def post_delete(callback: CallbackQuery):
    post_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)
    await db.delete_scheduled_post(post_id)
    await callback.message.edit_text(_(lang, "auto_post_deleted"))
    await callback.answer()


# ========== Adminlar boshqaruvi ==========
@router.message(lambda m: is_super_admin(m.from_user.id) and any(
    m.text == LOCALES[l]["admins_btn"] for l in LOCALES))
async def admins_menu(message: Message):
    lang = await db.get_user_language(message.from_user.id)
    admins = await db.get_admins()
    super_ids = set(ADMIN_IDS)
    if not admins:
        await message.answer(
            _(lang, "admins_empty"),
            reply_markup=admins_keyboard(lang, [], super_ids)
        )
    else:
        await message.answer(
            _(lang, "admins_list", count=len(admins)),
            reply_markup=admins_keyboard(lang, admins, super_ids),
            parse_mode="HTML"
        )


@router.callback_query(F.data == "admin_add")
async def admin_add_start(callback: CallbackQuery, state: FSMContext):
    if not is_super_admin(callback.from_user.id):
        await callback.answer("❌", show_alert=True)
        return
    lang = await db.get_user_language(callback.from_user.id)
    await state.set_state(AddAdmin.waiting_user)
    await callback.message.answer(_(lang, "admin_enter_user"),
                                   reply_markup=cancel_keyboard(lang), parse_mode="HTML")
    await callback.answer()


@router.message(AddAdmin.waiting_user)
async def admin_user_received(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    text = message.text.strip().lstrip("@")

    # ID yoki username orqali topish
    if text.isdigit():
        user = await db.get_user(int(text))
    else:
        async with db.pool.acquire() as conn:
            user = await conn.fetchrow(
                "SELECT * FROM users WHERE username = $1", text
            )

    if not user:
        await message.answer(_(lang, "admin_not_found"))
        return

    if is_admin(user['user_id']):
        await message.answer(_(lang, "admin_already"))
        return

    await db.add_admin(user['user_id'], user['username'] or "", user['full_name'] or "", message.from_user.id)
    await reload_admin_cache()
    await state.clear()
    await message.answer(
        _(lang, "admin_added", name=user['full_name'] or user['username'] or str(user['user_id'])),
        reply_markup=admin_panel_keyboard(lang, is_super_admin(message.from_user.id)),
        parse_mode="HTML"
    )


@router.callback_query(F.data.startswith("admin_remove:"))
async def admin_remove(callback: CallbackQuery):
    if not is_super_admin(callback.from_user.id):
        await callback.answer("❌", show_alert=True)
        return
    user_id = int(callback.data.split(":")[1])
    lang = await db.get_user_language(callback.from_user.id)

    if is_super_admin(user_id):
        await callback.answer(_(lang, "admin_is_super"), show_alert=True)
        return

    await db.remove_admin(user_id)
    await reload_admin_cache()

    admins = await db.get_admins()
    super_ids = set(ADMIN_IDS)
    await callback.message.edit_text(
        _(lang, "admins_list", count=len(admins)) if admins else _(lang, "admins_empty"),
        reply_markup=admins_keyboard(lang, admins, super_ids),
        parse_mode="HTML"
    )
    await callback.answer(_(lang, "admin_removed"))


@router.callback_query(F.data == "admin_noop")
async def admin_noop(callback: CallbackQuery):
    await callback.answer()


# ========== Broadcast ==========
@router.message(lambda m: is_admin(m.from_user.id) and any(
    m.text == LOCALES[l]["broadcast"] for l in LOCALES))
async def broadcast_start(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)
    await state.set_state(Broadcast.waiting_content)
    await message.answer(_(lang, "broadcast_send_content"), reply_markup=cancel_keyboard(lang))


@router.message(Broadcast.waiting_content)
async def broadcast_content_received(message: Message, state: FSMContext):
    lang = await db.get_user_language(message.from_user.id)

    if message.photo:
        msg_type, file_id, text = "photo", message.photo[-1].file_id, message.caption or ""
    elif message.video:
        msg_type, file_id, text = "video", message.video.file_id, message.caption or ""
    elif message.text:
        msg_type, file_id, text = "text", None, message.text
    else:
        await message.answer("❌ Faqat matn, rasm yoki video yuboring.")
        return

    channels = await db.get_bot_channels()
    await state.update_data(
        msg_type=msg_type, file_id=file_id, text=text,
        selected_channels=[], send_to_users=True
    )
    await state.set_state(Broadcast.selecting_targets)

    await message.answer(
        _(lang, "broadcast_select_targets"),
        reply_markup=broadcast_targets_keyboard(lang, channels, set(), True),
        parse_mode="HTML"
    )


async def _send_broadcast_msg(bot, target_id, data):
    if data['msg_type'] == 'text':
        await bot.send_message(target_id, data['text'])
    elif data['msg_type'] == 'photo':
        await bot.send_photo(target_id, data['file_id'], caption=data['text'])
    elif data['msg_type'] == 'video':
        await bot.send_video(target_id, data['file_id'], caption=data['text'])


@router.callback_query(F.data == "bt_users")
async def bt_toggle_users(callback: CallbackQuery, state: FSMContext):
    lang = await db.get_user_language(callback.from_user.id)
    data = await state.get_data()
    send_to_users = not data.get('send_to_users', True)
    await state.update_data(send_to_users=send_to_users)
    channels = await db.get_bot_channels()
    selected = set(data.get('selected_channels', []))
    await callback.message.edit_reply_markup(
        reply_markup=broadcast_targets_keyboard(lang, channels, selected, send_to_users)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("bt_ch:"))
async def bt_toggle_channel(callback: CallbackQuery, state: FSMContext):
    lang = await db.get_user_language(callback.from_user.id)
    channel_id = int(callback.data.split(":")[1])
    data = await state.get_data()
    selected = set(data.get('selected_channels', []))
    if channel_id in selected:
        selected.discard(channel_id)
    else:
        selected.add(channel_id)
    await state.update_data(selected_channels=list(selected))
    channels = await db.get_bot_channels()
    send_to_users = data.get('send_to_users', True)
    await callback.message.edit_reply_markup(
        reply_markup=broadcast_targets_keyboard(lang, channels, selected, send_to_users)
    )
    await callback.answer()


@router.callback_query(F.data == "bt_send")
async def bt_send(callback: CallbackQuery, state: FSMContext):
    lang = await db.get_user_language(callback.from_user.id)
    data = await state.get_data()
    send_to_users = data.get('send_to_users', True)
    selected_channels = data.get('selected_channels', [])

    if not send_to_users and not selected_channels:
        await callback.answer(_(lang, "broadcast_no_targets"), show_alert=True)
        return

    await state.clear()

    # Jami manzillar soni
    total = 0
    if send_to_users:
        total += await db.get_users_count()
    total += len(selected_channels)

    status_msg = await callback.message.edit_text(
        _(lang, "broadcast_sending", count=total),
        parse_mode="HTML"
    )

    success = 0
    failed = 0

    # Foydalanuvchilarga yuborish
    if send_to_users:
        for user_id in await db.get_all_user_ids():
            try:
                await _send_broadcast_msg(callback.bot, user_id, data)
                success += 1
            except Exception:
                failed += 1

    # Kanallarga yuborish
    for channel_id in selected_channels:
        try:
            await _send_broadcast_msg(callback.bot, channel_id, data)
            success += 1
        except Exception:
            failed += 1

    await status_msg.edit_text(
        _(lang, "broadcast_done", success=success, failed=failed),
        parse_mode="HTML"
    )
    await callback.message.answer(
        _(lang, "admin_panel"),
        reply_markup=admin_panel_keyboard(lang, is_super_admin(callback.from_user.id)),
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "bt_cancel")
async def bt_cancel(callback: CallbackQuery, state: FSMContext):
    lang = await db.get_user_language(callback.from_user.id)
    await state.clear()
    await callback.message.edit_text(_(lang, "broadcast_cancelled"))
    await callback.message.answer(
        _(lang, "admin_panel"),
        reply_markup=admin_panel_keyboard(lang, is_super_admin(callback.from_user.id)),
        parse_mode="HTML"
    )
    await callback.answer()


# ========== Statistika ==========
@router.message(lambda m: is_admin(m.from_user.id) and any(
    m.text == LOCALES[l]["statistics"] for l in LOCALES))
async def show_stats(message: Message):
    lang = await db.get_user_language(message.from_user.id)

    async with db.pool.acquire() as conn:
        users = await conn.fetchval("SELECT COUNT(*) FROM users")
        total = await conn.fetchval("SELECT COUNT(*) FROM contests")
        active = await conn.fetchval("SELECT COUNT(*) FROM contests WHERE status='active'")
        finished = await conn.fetchval("SELECT COUNT(*) FROM contests WHERE status='finished'")

    await message.answer(
        _(lang, "stats_text",
          users=users, contests=total, active=active, finished=finished),
        parse_mode="HTML"
    )
