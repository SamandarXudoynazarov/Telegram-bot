import asyncio
import logging
from datetime import datetime

from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode, ChatMemberStatus
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import ChatMemberUpdated, MessageReactionUpdated
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from config import BOT_TOKEN
from database import db
from handlers import user, admin

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


async def send_scheduled_posts(bot: Bot):
    """Belgilangan vaqtda postlarni kanallarga yuboradi"""
    try:
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        posts = await db.get_active_scheduled_posts_by_time(current_time)
        channels = await db.get_bot_channels()
        if not channels:
            return
        for post in posts:
            for channel in channels:
                try:
                    if post['message_type'] == 'text':
                        await bot.send_message(channel['channel_id'], post['text'])
                    elif post['message_type'] == 'photo':
                        await bot.send_photo(channel['channel_id'], post['file_id'], caption=post['text'] or "")
                    elif post['message_type'] == 'video':
                        await bot.send_video(channel['channel_id'], post['file_id'], caption=post['text'] or "")
                except Exception:
                    pass
    except Exception as e:
        logger.exception(f"send_scheduled_posts error: {e}")


async def send_daily_banners(bot: Bot):
    """Har daqiqada ishlab, belgilangan vaqtda banner yuboradi"""
    try:
        now = datetime.now()
        current_time = now.strftime("%H:%M")
        contests = await db.get_active_contests_with_announce_time()
        for contest in contests:
            if contest['daily_announce_time'] == current_time:
                from handlers.admin import send_contest_banner
                await send_contest_banner(bot, contest)
    except Exception as e:
        logger.exception(f"send_daily_banners error: {e}")


async def send_ending_reminders(bot: Bot):
    """Konkurs tugashiga 1 soat qolganda ishtirokchilarga eslatma yuboradi"""
    try:
        contests = await db.get_contests_ending_soon(minutes=60)
        for contest in contests:
            participants = await db.get_participants(contest['id'])
            if not participants:
                await db.mark_reminder_sent(contest['id'])
                continue

            now = datetime.now()
            minutes_left = int((contest['end_date'] - now).total_seconds() / 60)

            for user_id in participants:
                try:
                    user_lang = await db.get_user_language(user_id)
                    from locales import _
                    await bot.send_message(
                        user_id,
                        _(user_lang, "contest_ending_soon",
                          title=contest['title'],
                          minutes=minutes_left),
                        parse_mode="HTML"
                    )
                except Exception:
                    pass

            await db.mark_reminder_sent(contest['id'])
            logger.info(f"Reminder sent for contest {contest['id']} ({len(participants)} participants)")
    except Exception as e:
        logger.exception(f"send_ending_reminders error: {e}")


async def auto_check_contests(bot: Bot):
    """
    Har daqiqada ishlaydigan vazifa:
    - Sanasiga ko'ra konkurslarni avtomatik boshlash
    - Tugash sanasi kelgan konkurslarni tugatish va g'oliblarni aniqlash
    """
    try:
        now = datetime.now()
        async with db.pool.acquire() as conn:
            # Boshlash vaqti kelgan draft konkurslarni aktivlashtirish
            to_start = await conn.fetch("""
                SELECT id FROM contests 
                WHERE status = 'draft' AND start_date <= $1
            """, now)
            for row in to_start:
                await db.update_contest_status(row['id'], 'active')
                logger.info(f"Contest {row['id']} auto-started")

            # Tugash vaqti kelgan aktiv konkurslarni tugatish
            to_finish = await conn.fetch("""
                SELECT id FROM contests 
                WHERE status = 'active' AND end_date <= $1
            """, now)
            for row in to_finish:
                # Avtomatik g'oliblarni aniqlash
                from handlers.admin import pick_and_announce_winners
                from config import ADMIN_IDS
                admin_id = ADMIN_IDS[0] if ADMIN_IDS else None
                if admin_id:
                    await pick_and_announce_winners(bot, row['id'], admin_id)
                    logger.info(f"Contest {row['id']} auto-finished")
    except Exception as e:
        logger.exception(f"auto_check_contests error: {e}")


NEGATIVE_REACTIONS = {'👎', '💩', '🤮', '😡', '🤬'}


async def on_message_reaction(event: MessageReactionUpdated):
    """Foydalanuvchi xabarga reaksiya qo'yganida"""
    if not event.user:
        return
    user_id = event.user.id
    channel_id = event.chat.id
    message_id = event.message_id

    contest_id = await db.get_contest_id_by_banner(channel_id, message_id)
    if not contest_id:
        return

    contest = await db.get_contest(contest_id)
    if not contest or contest['status'] != 'active' or not contest.get('reaction_required'):
        return

    # Negativ emojilardan tashqari istalgan reaksiya qabul qilinadi
    new_reactions = event.new_reaction or []
    has_valid = any(
        getattr(r, 'emoji', None) not in NEGATIVE_REACTIONS
        for r in new_reactions
        if getattr(r, 'emoji', None)
    )
    if has_valid:
        await db.add_reaction(contest_id, user_id)


async def on_bot_chat_member_updated(event: ChatMemberUpdated):
    """Bot kanalga admin bo'lganda yoki o'chirilganda"""
    chat = event.chat
    if chat.type not in ("channel", "supergroup"):
        return

    new_status = event.new_chat_member.status
    if new_status in (ChatMemberStatus.ADMINISTRATOR, ChatMemberStatus.CREATOR):
        await db.add_bot_channel(
            channel_id=chat.id,
            title=chat.title or "",
            username=chat.username or ""
        )
    elif new_status in (ChatMemberStatus.LEFT, ChatMemberStatus.KICKED, ChatMemberStatus.MEMBER):
        await db.remove_bot_channel(chat.id)


async def main():
    if BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        logger.error("❌ BOT_TOKEN belgilanmagan! .env faylini to'ldiring")
        return

    # Bazaga ulanish
    logger.info("Connecting to database...")
    await db.connect()
    logger.info("✅ Database connected")

    from handlers.admin import reload_admin_cache
    await reload_admin_cache()
    logger.info("✅ Admin cache loaded")

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher(storage=MemoryStorage())

    # Bot kanal admin eventini kuzatish
    dp.my_chat_member.register(on_bot_chat_member_updated)

    # Reaksiyalarni kuzatish
    dp.message_reaction.register(on_message_reaction)

    # Routerlarni ulash (admin birinchi!)
    dp.include_router(admin.router)
    dp.include_router(user.router)

    # Scheduler (avtomatik vazifalar)
    scheduler = AsyncIOScheduler()
    scheduler.add_job(auto_check_contests, 'interval', minutes=1, args=[bot])
    scheduler.add_job(send_daily_banners, 'interval', minutes=1, args=[bot])
    scheduler.add_job(send_scheduled_posts, 'interval', minutes=1, args=[bot])
    scheduler.add_job(send_ending_reminders, 'interval', minutes=1, args=[bot])
    scheduler.start()
    logger.info("✅ Scheduler started")

    try:
        logger.info("🚀 Bot started!")
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(
            bot,
            allowed_updates=["message", "callback_query", "my_chat_member",
                             "message_reaction", "chat_member"]
        )
    finally:
        scheduler.shutdown()
        await bot.session.close()
        await db.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot stopped")
