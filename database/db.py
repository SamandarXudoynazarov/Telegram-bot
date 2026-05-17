import asyncpg
from typing import Optional, List
from config import DATABASE_URL


class Database:
    def __init__(self):
        self.pool: Optional[asyncpg.Pool] = None

    async def connect(self):
        """Bazaga ulanish"""
        self.pool = await asyncpg.create_pool(DATABASE_URL)
        await self.create_tables()

    async def close(self):
        """Bazadan uzilish"""
        if self.pool:
            await self.pool.close()

    async def create_tables(self):
        """Jadvallarni yaratish"""
        async with self.pool.acquire() as conn:
            # Foydalanuvchilar
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id BIGINT PRIMARY KEY,
                    username VARCHAR(255),
                    full_name VARCHAR(255),
                    language VARCHAR(5) DEFAULT 'uz',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Konkurslar
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS contests (
                    id SERIAL PRIMARY KEY,
                    title VARCHAR(500) NOT NULL,
                    description TEXT,
                    prizes TEXT,
                    winners_count INTEGER DEFAULT 1,
                    max_participants INTEGER,
                    start_date TIMESTAMP,
                    end_date TIMESTAMP,
                    status VARCHAR(20) DEFAULT 'draft',
                    created_by BIGINT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    finished_at TIMESTAMP
                )
            """)
            # status: draft, active, finished, cancelled

            # Majburiy kanallar
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS contest_channels (
                    id SERIAL PRIMARY KEY,
                    contest_id INTEGER REFERENCES contests(id) ON DELETE CASCADE,
                    channel_id BIGINT NOT NULL,
                    channel_username VARCHAR(255),
                    channel_title VARCHAR(255),
                    channel_link VARCHAR(500)
                )
            """)

            # Ishtirokchilar
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS participants (
                    id SERIAL PRIMARY KEY,
                    contest_id INTEGER REFERENCES contests(id) ON DELETE CASCADE,
                    user_id BIGINT NOT NULL,
                    joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(contest_id, user_id)
                )
            """)

            # G'oliblar
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS winners (
                    id SERIAL PRIMARY KEY,
                    contest_id INTEGER REFERENCES contests(id) ON DELETE CASCADE,
                    user_id BIGINT NOT NULL,
                    position INTEGER,
                    selected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # daily_announce_time ustunini qo'shish (mavjud bo'lmasa)
            await conn.execute("""
                ALTER TABLE contests
                ADD COLUMN IF NOT EXISTS daily_announce_time VARCHAR(5)
            """)

            # banner_photo ustunini qo'shish (mavjud bo'lmasa)
            await conn.execute("""
                ALTER TABLE contests
                ADD COLUMN IF NOT EXISTS banner_photo VARCHAR(255)
            """)

            # reaction_required va reaction_emoji ustunlarini qo'shish
            await conn.execute("""
                ALTER TABLE contests
                ADD COLUMN IF NOT EXISTS reaction_required BOOLEAN DEFAULT FALSE
            """)
            await conn.execute("""
                ALTER TABLE contests
                ADD COLUMN IF NOT EXISTS reaction_emoji VARCHAR(10)
            """)

            # reminder_sent ustunini qo'shish
            await conn.execute("""
                ALTER TABLE contests
                ADD COLUMN IF NOT EXISTS reminder_sent BOOLEAN DEFAULT FALSE
            """)

            # Banner xabarlar (kanal + message_id)
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS contest_banners (
                    id SERIAL PRIMARY KEY,
                    contest_id INTEGER REFERENCES contests(id) ON DELETE CASCADE,
                    channel_id BIGINT NOT NULL,
                    message_id BIGINT NOT NULL
                )
            """)

            # Reaksiya bosgan foydalanuvchilar
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS contest_reactions (
                    id SERIAL PRIMARY KEY,
                    contest_id INTEGER NOT NULL,
                    user_id BIGINT NOT NULL,
                    UNIQUE(contest_id, user_id)
                )
            """)

            # Bot admin bo'lgan kanallar
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS bot_channels (
                    channel_id BIGINT PRIMARY KEY,
                    channel_title VARCHAR(255),
                    channel_username VARCHAR(255),
                    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Qo'shimcha adminlar
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS admins (
                    user_id BIGINT PRIMARY KEY,
                    username VARCHAR(255),
                    full_name VARCHAR(255),
                    added_by BIGINT,
                    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Avtomatik postlar
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS scheduled_posts (
                    id SERIAL PRIMARY KEY,
                    message_type VARCHAR(10) NOT NULL,
                    text TEXT,
                    file_id VARCHAR(255),
                    schedule_time VARCHAR(5) NOT NULL,
                    is_active BOOLEAN DEFAULT TRUE,
                    created_by BIGINT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    # ========== Foydalanuvchilar ==========
    async def add_user(self, user_id: int, username: str, full_name: str, language: str = 'uz'):
        async with self.pool.acquire() as conn:
            await conn.execute("""
                INSERT INTO users (user_id, username, full_name, language)
                VALUES ($1, $2, $3, $4)
                ON CONFLICT (user_id) DO UPDATE 
                SET username = $2, full_name = $3
            """, user_id, username, full_name, language)

    async def get_user(self, user_id: int):
        async with self.pool.acquire() as conn:
            return await conn.fetchrow("SELECT * FROM users WHERE user_id = $1", user_id)

    async def set_user_language(self, user_id: int, language: str):
        async with self.pool.acquire() as conn:
            await conn.execute("UPDATE users SET language = $1 WHERE user_id = $2", language, user_id)

    # ========== Adminlar ==========
    async def add_admin(self, user_id: int, username: str, full_name: str, added_by: int):
        async with self.pool.acquire() as conn:
            await conn.execute("""
                INSERT INTO admins (user_id, username, full_name, added_by)
                VALUES ($1, $2, $3, $4)
                ON CONFLICT (user_id) DO UPDATE
                SET username = $2, full_name = $3
            """, user_id, username, full_name, added_by)

    async def remove_admin(self, user_id: int):
        async with self.pool.acquire() as conn:
            await conn.execute("DELETE FROM admins WHERE user_id = $1", user_id)

    async def get_admins(self):
        async with self.pool.acquire() as conn:
            return await conn.fetch("SELECT * FROM admins ORDER BY added_at")

    async def get_all_user_ids(self) -> List[int]:
        async with self.pool.acquire() as conn:
            rows = await conn.fetch("SELECT user_id FROM users")
            return [row['user_id'] for row in rows]

    async def get_users_count(self) -> int:
        async with self.pool.acquire() as conn:
            return await conn.fetchval("SELECT COUNT(*) FROM users")

    async def get_user_language(self, user_id: int) -> str:
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow("SELECT language FROM users WHERE user_id = $1", user_id)
            return row['language'] if row else 'uz'

    # ========== Konkurslar ==========
    async def create_contest(self, title: str, description: str, prizes: str,
                             winners_count: int, max_participants: Optional[int],
                             start_date, end_date, created_by: int,
                             banner_photo: str = None,
                             reaction_required: bool = False) -> int:
        async with self.pool.acquire() as conn:
            return await conn.fetchval("""
                INSERT INTO contests (title, description, prizes, winners_count,
                    max_participants, start_date, end_date, created_by, status, banner_photo,
                    reaction_required)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8, 'draft', $9, $10)
                RETURNING id
            """, title, description, prizes, winners_count, max_participants,
                start_date, end_date, created_by, banner_photo, reaction_required)

    async def get_contest(self, contest_id: int):
        async with self.pool.acquire() as conn:
            return await conn.fetchrow("SELECT * FROM contests WHERE id = $1", contest_id)

    async def get_active_contests(self):
        async with self.pool.acquire() as conn:
            return await conn.fetch("SELECT * FROM contests WHERE status = 'active' ORDER BY id DESC")

    async def get_all_contests(self):
        async with self.pool.acquire() as conn:
            return await conn.fetch("SELECT * FROM contests ORDER BY id DESC LIMIT 50")

    async def update_contest_status(self, contest_id: int, status: str):
        async with self.pool.acquire() as conn:
            if status == 'finished':
                await conn.execute("""
                    UPDATE contests SET status = $1, finished_at = CURRENT_TIMESTAMP 
                    WHERE id = $2
                """, status, contest_id)
            else:
                await conn.execute("UPDATE contests SET status = $1 WHERE id = $2", status, contest_id)

    async def get_contest_stats(self, contest_id: int) -> dict:
        """Konkurs bo'yicha batafsil statistika"""
        async with self.pool.acquire() as conn:
            participants = await conn.fetchval(
                "SELECT COUNT(*) FROM participants WHERE contest_id = $1", contest_id
            )
            reactions = await conn.fetchval(
                "SELECT COUNT(*) FROM contest_reactions WHERE contest_id = $1", contest_id
            )
            winners = await conn.fetchval(
                "SELECT COUNT(*) FROM winners WHERE contest_id = $1", contest_id
            )
            # So'nggi 7 kunlik kunlik qo'shilishlar
            daily = await conn.fetch("""
                SELECT DATE(joined_at) AS day, COUNT(*) AS cnt
                FROM participants
                WHERE contest_id = $1
                  AND joined_at >= NOW() - INTERVAL '7 days'
                GROUP BY DATE(joined_at)
                ORDER BY day
            """, contest_id)
        return {
            'participants': participants,
            'reactions': reactions,
            'winners': winners,
            'daily': daily,
        }

    async def get_contests_ending_soon(self, minutes: int = 60):
        """Tugashiga `minutes` minut qolgan va eslatma yuborilmagan konkurslar"""
        async with self.pool.acquire() as conn:
            return await conn.fetch("""
                SELECT * FROM contests
                WHERE status = 'active'
                  AND reminder_sent = FALSE
                  AND end_date <= NOW() + ($1 * INTERVAL '1 minute')
                  AND end_date > NOW()
            """, minutes)

    async def mark_reminder_sent(self, contest_id: int):
        async with self.pool.acquire() as conn:
            await conn.execute(
                "UPDATE contests SET reminder_sent = TRUE WHERE id = $1", contest_id
            )

    async def update_contest_field(self, contest_id: int, field: str, value):
        allowed = {'title', 'description', 'prizes', 'winners_count', 'end_date', 'banner_photo'}
        if field not in allowed:
            raise ValueError(f"Field {field} not allowed")
        async with self.pool.acquire() as conn:
            await conn.execute(
                f"UPDATE contests SET {field} = $1 WHERE id = $2", value, contest_id
            )

    async def delete_contest(self, contest_id: int):
        async with self.pool.acquire() as conn:
            await conn.execute("DELETE FROM contests WHERE id = $1", contest_id)

    # ========== Kanallar ==========
    async def add_channel(self, contest_id: int, channel_id: int, username: str,
                          title: str, link: str):
        async with self.pool.acquire() as conn:
            await conn.execute("""
                INSERT INTO contest_channels (contest_id, channel_id, channel_username, 
                    channel_title, channel_link)
                VALUES ($1, $2, $3, $4, $5)
            """, contest_id, channel_id, username, title, link)

    async def get_contest_channels(self, contest_id: int):
        async with self.pool.acquire() as conn:
            return await conn.fetch("""
                SELECT * FROM contest_channels WHERE contest_id = $1
            """, contest_id)

    async def remove_channel(self, channel_row_id: int):
        async with self.pool.acquire() as conn:
            await conn.execute("DELETE FROM contest_channels WHERE id = $1", channel_row_id)

    # ========== Ishtirokchilar ==========
    async def add_participant(self, contest_id: int, user_id: int) -> bool:
        async with self.pool.acquire() as conn:
            try:
                await conn.execute("""
                    INSERT INTO participants (contest_id, user_id)
                    VALUES ($1, $2)
                """, contest_id, user_id)
                return True
            except asyncpg.UniqueViolationError:
                return False

    async def is_participant(self, contest_id: int, user_id: int) -> bool:
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow("""
                SELECT 1 FROM participants WHERE contest_id = $1 AND user_id = $2
            """, contest_id, user_id)
            return row is not None

    async def get_participants_count(self, contest_id: int) -> int:
        async with self.pool.acquire() as conn:
            return await conn.fetchval("""
                SELECT COUNT(*) FROM participants WHERE contest_id = $1
            """, contest_id)

    async def get_participants_detailed(self, contest_id: int):
        async with self.pool.acquire() as conn:
            return await conn.fetch("""
                SELECT p.user_id, p.joined_at, u.full_name, u.username
                FROM participants p
                LEFT JOIN users u ON p.user_id = u.user_id
                WHERE p.contest_id = $1
                ORDER BY p.joined_at
            """, contest_id)

    async def get_participants(self, contest_id: int) -> List[int]:
        async with self.pool.acquire() as conn:
            rows = await conn.fetch("""
                SELECT user_id FROM participants WHERE contest_id = $1
            """, contest_id)
            return [row['user_id'] for row in rows]

    # ========== G'oliblar ==========
    async def add_winner(self, contest_id: int, user_id: int, position: int):
        async with self.pool.acquire() as conn:
            await conn.execute("""
                INSERT INTO winners (contest_id, user_id, position)
                VALUES ($1, $2, $3)
            """, contest_id, user_id, position)

    async def get_winners(self, contest_id: int):
        async with self.pool.acquire() as conn:
            return await conn.fetch("""
                SELECT w.*, u.username, u.full_name 
                FROM winners w
                LEFT JOIN users u ON w.user_id = u.user_id
                WHERE w.contest_id = $1
                ORDER BY w.position
            """, contest_id)

    async def clear_winners(self, contest_id: int):
        async with self.pool.acquire() as conn:
            await conn.execute("DELETE FROM winners WHERE contest_id = $1", contest_id)

    # ========== Bot kanallari ==========
    # ========== Avtomatik postlar ==========
    async def add_scheduled_post(self, message_type: str, text: str,
                                  file_id: str, schedule_time: str, created_by: int) -> int:
        async with self.pool.acquire() as conn:
            return await conn.fetchval("""
                INSERT INTO scheduled_posts (message_type, text, file_id, schedule_time, created_by)
                VALUES ($1, $2, $3, $4, $5) RETURNING id
            """, message_type, text, file_id, schedule_time, created_by)

    async def get_scheduled_posts(self, created_by: int = None):
        async with self.pool.acquire() as conn:
            if created_by:
                return await conn.fetch(
                    "SELECT * FROM scheduled_posts WHERE created_by = $1 ORDER BY schedule_time",
                    created_by
                )
            return await conn.fetch("SELECT * FROM scheduled_posts ORDER BY schedule_time")

    async def get_active_scheduled_posts_by_time(self, time_str: str):
        async with self.pool.acquire() as conn:
            return await conn.fetch("""
                SELECT * FROM scheduled_posts
                WHERE is_active = TRUE AND schedule_time = $1
            """, time_str)

    async def delete_scheduled_post(self, post_id: int):
        async with self.pool.acquire() as conn:
            await conn.execute("DELETE FROM scheduled_posts WHERE id = $1", post_id)

    async def toggle_scheduled_post(self, post_id: int, is_active: bool):
        async with self.pool.acquire() as conn:
            await conn.execute(
                "UPDATE scheduled_posts SET is_active = $1 WHERE id = $2",
                is_active, post_id
            )

    async def add_bot_channel(self, channel_id: int, title: str, username: str):
        async with self.pool.acquire() as conn:
            await conn.execute("""
                INSERT INTO bot_channels (channel_id, channel_title, channel_username)
                VALUES ($1, $2, $3)
                ON CONFLICT (channel_id) DO UPDATE
                SET channel_title = $2, channel_username = $3
            """, channel_id, title, username)

    async def remove_bot_channel(self, channel_id: int):
        async with self.pool.acquire() as conn:
            await conn.execute("DELETE FROM bot_channels WHERE channel_id = $1", channel_id)

    async def set_daily_announce_time(self, contest_id: int, time_str: str):
        async with self.pool.acquire() as conn:
            await conn.execute(
                "UPDATE contests SET daily_announce_time = $1 WHERE id = $2",
                time_str, contest_id
            )

    async def get_active_contests_with_announce_time(self):
        async with self.pool.acquire() as conn:
            return await conn.fetch("""
                SELECT * FROM contests
                WHERE status = 'active' AND daily_announce_time IS NOT NULL
            """)

    async def get_bot_channels(self):
        async with self.pool.acquire() as conn:
            return await conn.fetch("SELECT * FROM bot_channels ORDER BY added_at DESC")

    # ========== Banner xabarlar ==========
    async def save_contest_banner(self, contest_id: int, channel_id: int, message_id: int):
        async with self.pool.acquire() as conn:
            await conn.execute("""
                INSERT INTO contest_banners (contest_id, channel_id, message_id)
                VALUES ($1, $2, $3)
            """, contest_id, channel_id, message_id)

    async def get_contest_banners(self, contest_id: int):
        async with self.pool.acquire() as conn:
            return await conn.fetch("""
                SELECT * FROM contest_banners WHERE contest_id = $1
            """, contest_id)

    async def get_contest_id_by_banner(self, channel_id: int, message_id: int):
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow("""
                SELECT contest_id FROM contest_banners
                WHERE channel_id = $1 AND message_id = $2
            """, channel_id, message_id)
            return row['contest_id'] if row else None

    # ========== Reaksiyalar ==========
    async def add_reaction(self, contest_id: int, user_id: int) -> bool:
        async with self.pool.acquire() as conn:
            try:
                await conn.execute("""
                    INSERT INTO contest_reactions (contest_id, user_id)
                    VALUES ($1, $2)
                """, contest_id, user_id)
                return True
            except asyncpg.UniqueViolationError:
                return False

    async def has_reaction(self, contest_id: int, user_id: int) -> bool:
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow("""
                SELECT 1 FROM contest_reactions WHERE contest_id = $1 AND user_id = $2
            """, contest_id, user_id)
            return row is not None

    async def get_reaction_users(self, contest_id: int) -> List[int]:
        async with self.pool.acquire() as conn:
            rows = await conn.fetch("""
                SELECT user_id FROM contest_reactions WHERE contest_id = $1
            """, contest_id)
            return [row['user_id'] for row in rows]


db = Database()
