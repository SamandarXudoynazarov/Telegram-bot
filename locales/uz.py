TEXTS = {
    # Umumiy
    "start": "👋 Assalomu alaykum, {name}!\n\nKonkurs botiga xush kelibsiz!",
    "choose_language": "🌐 Tilni tanlang:",
    "language_changed": "✅ Til o'zbekchaga o'zgartirildi!",
    "main_menu": "🏠 Asosiy menyu",
    "back": "◀️ Orqaga",
    "cancel": "❌ Bekor qilish",
    "cancelled": "❌ Bekor qilindi",
    "skip": "⏭ O'tkazib yuborish",
    "done": "✅ Tayyor",
    "yes": "✅ Ha",
    "no": "❌ Yo'q",

    # Foydalanuvchi menyusi
    "active_contests": "🎉 Aktiv konkurslar",
    "my_contests": "📋 Mening konkurslarim",
    "change_language": "🌐 Tilni o'zgartirish",
    "help": "ℹ️ Yordam",

    # Konkurslar ro'yxati
    "no_active_contests": "😔 Hozircha aktiv konkurslar yo'q.",
    "contest_info": (
        "🎉 <b>{title}</b>\n\n"
        "📝 {description}\n\n"
        "🎁 <b>Sovrinlar:</b>\n{prizes}\n\n"
        "🏆 <b>G'oliblar soni:</b> {winners_count}\n"
        "👥 <b>Ishtirokchilar:</b> {participants}{max_part}\n"
        "📅 <b>Boshlanish:</b> {start_date}\n"
        "📅 <b>Tugash:</b> {end_date}"
    ),
    "join_contest": "✅ Qatnashish",
    "share_btn": "📤 Ulashish",
    "already_joined": "✅ Siz qatnashgansiz!",
    "joined_success": "🎉 Tabriklaymiz! Siz konkursda qatnashyapsiz!",
    "not_subscribed": (
        "❌ Konkursda qatnashish uchun quyidagi kanallarga obuna bo'lishingiz shart:\n\n{channels}\n\n"
        "Obuna bo'lganingizdan keyin \"🔄 Tekshirish\" tugmasini bosing."
    ),
    "check_subscription": "🔄 Tekshirish",
    "contest_not_active": "❌ Bu konkurs hozir aktiv emas.",
    "contest_full": "❌ Konkurs ishtirokchilar sonining maksimumiga yetdi!",

    # Admin menyusi
    "admin_panel": "👑 <b>Admin panel</b>",
    "create_contest": "➕ Konkurs yaratish",
    "manage_contests": "📋 Konkurslarni boshqarish",
    "statistics": "📊 Statistika",
    "not_admin": "❌ Siz admin emassiz!",

    # Konkurs yaratish
    "enter_title": "📝 Konkurs nomini kiriting:",
    "enter_description": "📝 Konkurs tavsifini kiriting:",
    "enter_prizes": "🎁 Sovrinlarni kiriting (masalan: 1-o'rin: iPhone, 2-o'rin: AirPods):",
    "enter_winners_count": "🏆 G'oliblar sonini kiriting (masalan: 3):",
    "enter_max_participants": (
        "👥 Maksimal ishtirokchilar sonini kiriting (masalan: 1000)\n"
        "Yoki cheksiz qilish uchun \"⏭ O'tkazib yuborish\" bosing:"
    ),
    "enter_start_date": (
        "📅 Boshlanish sanasini kiriting.\n"
        "Format: YYYY-MM-DD HH:MM\n"
        "Masalan: 2026-05-01 10:00"
    ),
    "enter_end_date": (
        "📅 Tugash sanasini kiriting.\n"
        "Format: YYYY-MM-DD HH:MM\n"
        "Masalan: 2026-05-10 18:00"
    ),
    "invalid_date": "❌ Noto'g'ri sana formati! Qayta urinib ko'ring.",
    "invalid_number": "❌ Iltimos, raqam kiriting!",
    "enter_banner_photo": (
        "🖼 Konkurs uchun rasm yuboring.\n"
        "Yoki rasmni o'tkazib yuborish uchun \"⏭ O'tkazib yuborish\" bosing."
    ),
    "add_channels": (
        "📢 Endi majburiy kanallarni qo'shing.\n\n"
        "Bot kanalga <b>admin</b> sifatida qo'shilgan bo'lishi kerak!\n\n"
        "Kanal @username yoki invite linkini yuboring.\n"
        "Tugatish uchun /done buyrug'ini yuboring."
    ),
    "channel_added": "✅ Kanal qo'shildi: {title}\n\nYana kanal qo'shish yoki /done bosing.",
    "channel_error": "❌ Kanalni qo'shib bo'lmadi. Bot kanalda admin ekanligiga ishonch hosil qiling.",
    "contest_created": (
        "✅ <b>Konkurs yaratildi!</b>\n\n"
        "ID: <code>{id}</code>\n"
        "Nomi: {title}\n\n"
        "Boshlash uchun \"🚀 Boshlash\" tugmasini bosing."
    ),
    "start_contest": "🚀 Konkursni boshlash",
    "contest_started": "🎉 Konkurs boshlandi! ID: {id}",
    "already_started": "⚠️ Konkurs allaqachon boshlangan!",

    # Boshqarish
    "select_contest": "📋 Konkursni tanlang:",
    "contest_status_draft": "📝 Qoralama",
    "contest_status_active": "🟢 Aktiv",
    "contest_status_finished": "🔴 Tugatilgan",
    "contest_status_cancelled": "⚫️ Bekor qilingan",
    "manage_buttons_start": "🚀 Boshlash",
    "manage_buttons_finish": "🏁 Tugatish",
    "manage_buttons_winners": "🎲 G'oliblarni aniqlash",
    "manage_buttons_participants": "👥 Ishtirokchilar",
    "manage_buttons_delete": "🗑 O'chirish",
    "confirm_delete": "⚠️ Haqiqatan o'chirmoqchimisiz?",
    "deleted": "✅ O'chirildi!",
    "manage_buttons_announce": "🕐 Kunlik eslatma vaqti",
    "enter_announce_time": "🕐 Har kuni qaysi vaqtda banner yuborilsin?\nFormat: HH:MM (masalan: 10:00)",
    "announce_time_set": "✅ Kunlik eslatma {time} ga sozlandi!",
    "announce_time_invalid": "❌ Noto'g'ri format! HH:MM ko'rinishida yozing (masalan: 10:00)",

    # G'oliblar
    "no_participants": "😔 Ishtirokchilar yo'q!",
    "winners_selected": "🎉 <b>G'oliblar aniqlandi!</b>\n\n{winners}",
    "winner_line": "{position}. {name} (@{username}) — ID: <code>{user_id}</code>",
    "winner_no_username": "{position}. {name} — ID: <code>{user_id}</code>",
    "contest_finished_notify": (
        "🏆 <b>Konkurs tugadi!</b>\n\n"
        "Konkurs: {title}\n\n"
        "G'oliblar:\n{winners}"
    ),
    "you_are_winner": (
        "🎉 <b>Tabriklaymiz! Siz {position}-o'rinni oldingiz!</b>\n\n"
        "🏆 Konkurs: {title}\n\n"
        "Mukofotingizni olish uchun admin bilan bog'laning:\n{admin_contact}"
    ),
    "you_lost": (
        "😔 Afsuski, <b>{title}</b> konkursimiz tugadi.\n\n"
        "Siz bu safar g'olib bo'la olmadingiz. Keyingi konkurslarda faolroq qatnashing va o'rinlarni oling! 💪"
    ),

    # Statistika
    "stats_text": (
        "📊 <b>Statistika</b>\n\n"
        "👥 Foydalanuvchilar: {users}\n"
        "🎉 Jami konkurslar: {contests}\n"
        "🟢 Aktiv konkurslar: {active}\n"
        "🏆 Tugatilgan: {finished}"
    ),

    # Maksimum yetdi
    # Avtomatik postlar
    "auto_posts": "📅 Avtomatik postlar",
    "auto_post_add": "➕ Post qo'shish",
    "auto_post_list": "📋 Postlar ro'yxati",
    "auto_post_send_content": "📨 Xabarni yuboring (matn, rasm yoki video):",
    "auto_post_send_time": "🕐 Vaqtni kiriting (HH:MM, masalan: 10:00):",
    "auto_post_saved": "✅ Post saqlandi! Har kuni {time} da kanalga yuboriladi.",
    "auto_post_invalid_time": "❌ Noto'g'ri vaqt formati! HH:MM ko'rinishida yozing.",
    "auto_post_empty": "📭 Hali hech qanday post yo'q.",
    "auto_post_item": "#{id} — {time} ⏰ | {status}\n{preview}",
    "auto_post_deleted": "✅ Post o'chirildi!",
    "auto_post_active": "🟢 Faol",
    "auto_post_inactive": "🔴 To'xtatilgan",

    "ask_reaction_required": (
        "👍 Ishtirokchilar uchun bannerga reaksiya bosish shart bo'lsinmi?\n\n"
        "Agar 'Ha' desangiz, foydalanuvchilar faqat banner xabariga emoji (👎💩 bundan tashqari) "
        "reaksiya bosganlardan g'olib tanlanadi."
    ),
    "reaction_not_done": "❌ Konkursda ishtirok etish uchun avval bannerga istalgan emoji reaksiya bosing!",

    "admins_btn": "👑 Adminlar",
    "admins_list": "👑 <b>Adminlar ro'yxati</b>\n\nJami: {count} ta admin",
    "admins_empty": "👑 Qo'shimcha adminlar yo'q.",
    "admin_add_btn": "➕ Admin qo'shish",
    "admin_enter_user": "👤 Admin qilmoqchi bo'lgan foydalanuvchining ID si yoki @username ni yuboring:\n\n<i>Foydalanuvchi botdan foydalanib qo'ygan bo'lishi kerak.</i>",
    "admin_added": "✅ <b>{name}</b> admin qilindi!",
    "admin_removed": "✅ Admin o'chirildi.",
    "admin_not_found": "❌ Foydalanuvchi topilmadi. U botdan foydalanib ko'rmagandir.",
    "admin_already": "⚠️ Bu foydalanuvchi allaqachon admin!",
    "admin_is_super": "⚠️ Bu foydalanuvchi asosiy admin — o'chirish mumkin emas.",
    "confirm_remove_admin": "⚠️ <b>{name}</b> ni adminlikdan olib tashlaysizmi?",

    "export_btn": "📥 Eksport (CSV)",
    "export_empty": "😔 Hali ishtirokchilar yo'q.",
    "export_caption": "📥 <b>{title}</b>\nJami: {count} ta ishtirokchi",

    "contest_stats_btn": "📊 Statistika",
    "contest_stats": (
        "📊 <b>Konkurs statistikasi</b>\n"
        "🏷 <b>{title}</b>\n\n"
        "👥 Ishtirokchilar: <b>{participants}</b>\n"
        "👍 Reaksiyalar: <b>{reactions}</b>\n"
        "🏆 G'oliblar: <b>{winners}</b>\n"
        "📊 Holat: {status}\n"
        "📅 Tugash: {end_date}\n"
        "{time_info}\n\n"
        "📈 <b>So'nggi 7 kun:</b>\n{daily}"
    ),
    "stats_time_left": "⏳ Qolgan vaqt: <b>{hours} soat {minutes} daqiqa</b>",
    "stats_finished_at": "✅ Tugatilgan: <b>{date}</b>",
    "stats_no_daily": "Ma'lumot yo'q",

    "contest_ending_soon": (
        "⏰ <b>Diqqat! Konkurs tugayapdi!</b>\n\n"
        "🏆 <b>{title}</b> konkursi <b>{minutes} daqiqadan</b> keyin tugaydi!\n\n"
        "Hali g'olib bo'lish imkoningiz bor — do'stlaringizni ham taklif qiling! 🚀"
    ),

    "edit_contest": "✏️ Tahrirlash",
    "edit_choose_field": "✏️ Qaysi maydonni o'zgartirmoqchisiz?",
    "edit_field_title": "📝 Nom",
    "edit_field_description": "📝 Tavsif",
    "edit_field_prizes": "🎁 Sovrinlar",
    "edit_field_winners_count": "🏆 G'oliblar soni",
    "edit_field_end_date": "📅 Tugash sanasi",
    "edit_field_banner": "🖼 Banner rasmi",
    "edit_enter_title": "📝 Yangi nomni kiriting:",
    "edit_enter_description": "📝 Yangi tavsifni kiriting:",
    "edit_enter_prizes": "🎁 Yangi sovrinlarni kiriting:",
    "edit_enter_winners_count": "🏆 Yangi g'oliblar sonini kiriting:",
    "edit_enter_end_date": "📅 Yangi tugash sanasini kiriting:\nFormat: YYYY-MM-DD HH:MM",
    "edit_enter_banner": "🖼 Yangi banner rasmini yuboring yoki \"⏭ O'tkazib yuborish\" bosib o'chirib tashlang:",
    "edit_saved": "✅ O'zgarish saqlandi!",

    "broadcast_select_targets": "📢 Xabar qayerga yuborilsin?\n\nKanallarni va foydalanuvchilarni tanlang, keyin <b>Yuborish</b> ni bosing.",
    "broadcast_no_targets": "⚠️ Kamida bitta manzil tanlang!",
    "broadcast_send_btn": "📤 Yuborish",
    "broadcast_users_target": "👥 Barcha foydalanuvchilar",
    "broadcast_no_channels": "⚠️ Bot hech qanday kanalda admin emas.",

    "broadcast": "📣 Xabar yuborish",
    "broadcast_send_content": "📨 Barcha foydalanuvchilarga yuboriladigan xabarni yuboring\n(matn, rasm yoki video):",
    "broadcast_confirm": "📣 Xabar <b>{count}</b> ta foydalanuvchiga yuboriladi.\n\nTasdiqlaysizmi?",
    "broadcast_sending": "⏳ Yuborilmoqda... ({count} ta foydalanuvchi)",
    "broadcast_done": "✅ Muvaffaqiyatli: <b>{success}</b> ta\n❌ Yetkazilmadi: <b>{failed}</b> ta",
    "broadcast_confirm_btn": "✅ Yuborish",
    "broadcast_cancel_btn": "❌ Bekor qilish",
    "broadcast_cancelled": "❌ Xabar yuborish bekor qilindi.",

    "max_reached_notify": "⚠️ Konkurs {id} maksimal ishtirokchilar soniga yetdi. /winner buyrug'i bilan g'oliblarni aniqlang.",
    "winner_command_usage": "Foydalanish: /winner <contest_id>",
    "help_text": (
        "ℹ️ <b>Yordam</b>\n\n"
        "Bu bot Telegram konkurslari uchun mo'ljallangan.\n\n"
        "<b>Foydalanuvchi uchun:</b>\n"
        "• Aktiv konkurslar ro'yxatini ko'ring\n"
        "• Kanallarga obuna bo'lib qatnashing\n"
        "• G'oliblardan biri bo'ling!\n\n"
        "<b>Admin uchun:</b>\n"
        "/admin - Admin panel\n"
        "/winner <id> - G'oliblarni aniqlash"
    ),
}
