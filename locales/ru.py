TEXTS = {
    "start": "👋 Здравствуйте, {name}!\n\nДобро пожаловать в бот конкурсов!",
    "choose_language": "🌐 Выберите язык:",
    "language_changed": "✅ Язык изменён на русский!",
    "main_menu": "🏠 Главное меню",
    "back": "◀️ Назад",
    "cancel": "❌ Отмена",
    "cancelled": "❌ Отменено",
    "skip": "⏭ Пропустить",
    "done": "✅ Готово",
    "yes": "✅ Да",
    "no": "❌ Нет",

    "active_contests": "🎉 Активные конкурсы",
    "my_contests": "📋 Мои конкурсы",
    "change_language": "🌐 Сменить язык",
    "help": "ℹ️ Помощь",

    "no_active_contests": "😔 Пока нет активных конкурсов.",
    "contest_info": (
        "🎉 <b>{title}</b>\n\n"
        "📝 {description}\n\n"
        "🎁 <b>Призы:</b>\n{prizes}\n\n"
        "🏆 <b>Количество победителей:</b> {winners_count}\n"
        "👥 <b>Участники:</b> {participants}{max_part}\n"
        "📅 <b>Начало:</b> {start_date}\n"
        "📅 <b>Окончание:</b> {end_date}"
    ),
    "join_contest": "✅ Участвовать",
    "share_btn": "📤 Поделиться",
    "already_joined": "✅ Вы уже участвуете!",
    "joined_success": "🎉 Поздравляем! Вы участвуете в конкурсе!",
    "not_subscribed": (
        "❌ Для участия подпишитесь на следующие каналы:\n\n{channels}\n\n"
        "После подписки нажмите \"🔄 Проверить\"."
    ),
    "check_subscription": "🔄 Проверить",
    "contest_not_active": "❌ Этот конкурс сейчас не активен.",
    "contest_full": "❌ Достигнуто максимальное число участников!",

    "admin_panel": "👑 <b>Админ-панель</b>",
    "create_contest": "➕ Создать конкурс",
    "manage_contests": "📋 Управление конкурсами",
    "statistics": "📊 Статистика",
    "not_admin": "❌ Вы не админ!",

    "enter_title": "📝 Введите название конкурса:",
    "enter_description": "📝 Введите описание конкурса:",
    "enter_prizes": "🎁 Введите призы (например: 1 место: iPhone, 2 место: AirPods):",
    "enter_winners_count": "🏆 Введите количество победителей (например: 3):",
    "enter_max_participants": (
        "👥 Введите максимальное число участников (например: 1000)\n"
        "Или нажмите \"⏭ Пропустить\" для неограниченного:"
    ),
    "enter_start_date": (
        "📅 Введите дату начала.\n"
        "Формат: YYYY-MM-DD HH:MM\n"
        "Например: 2026-05-01 10:00"
    ),
    "enter_end_date": (
        "📅 Введите дату окончания.\n"
        "Формат: YYYY-MM-DD HH:MM\n"
        "Например: 2026-05-10 18:00"
    ),
    "invalid_date": "❌ Неверный формат даты! Попробуйте ещё раз.",
    "invalid_number": "❌ Пожалуйста, введите число!",
    "enter_banner_photo": (
        "🖼 Отправьте изображение для конкурса.\n"
        "Или нажмите \"⏭ Пропустить\" чтобы пропустить."
    ),
    "add_channels": (
        "📢 Теперь добавьте обязательные каналы.\n\n"
        "Бот должен быть <b>админом</b> в канале!\n\n"
        "Отправьте @username или invite-ссылку канала.\n"
        "Для завершения отправьте /done."
    ),
    "channel_added": "✅ Канал добавлен: {title}\n\nДобавьте ещё или нажмите /done.",
    "channel_error": "❌ Не удалось добавить канал. Убедитесь, что бот является админом.",
    "contest_created": (
        "✅ <b>Конкурс создан!</b>\n\n"
        "ID: <code>{id}</code>\n"
        "Название: {title}\n\n"
        "Нажмите \"🚀 Запустить\" для старта."
    ),
    "start_contest": "🚀 Запустить конкурс",
    "contest_started": "🎉 Конкурс запущен! ID: {id}",
    "already_started": "⚠️ Конкурс уже запущен!",

    "select_contest": "📋 Выберите конкурс:",
    "contest_status_draft": "📝 Черновик",
    "contest_status_active": "🟢 Активен",
    "contest_status_finished": "🔴 Завершён",
    "contest_status_cancelled": "⚫️ Отменён",
    "manage_buttons_start": "🚀 Запустить",
    "manage_buttons_finish": "🏁 Завершить",
    "manage_buttons_winners": "🎲 Выбрать победителей",
    "manage_buttons_participants": "👥 Участники",
    "manage_buttons_delete": "🗑 Удалить",
    "confirm_delete": "⚠️ Точно удалить?",
    "deleted": "✅ Удалено!",
    "manage_buttons_announce": "🕐 Время ежедневного напоминания",
    "enter_announce_time": "🕐 В какое время каждый день отправлять баннер?\nФормат: HH:MM (например: 10:00)",
    "announce_time_set": "✅ Ежедневное напоминание установлено на {time}!",
    "announce_time_invalid": "❌ Неверный формат! Введите в виде HH:MM (например: 10:00)",

    "no_participants": "😔 Нет участников!",
    "winners_selected": "🎉 <b>Победители выбраны!</b>\n\n{winners}",
    "winner_line": "{position}. {name} (@{username}) — ID: <code>{user_id}</code>",
    "winner_no_username": "{position}. {name} — ID: <code>{user_id}</code>",
    "contest_finished_notify": (
        "🏆 <b>Конкурс завершён!</b>\n\n"
        "Конкурс: {title}\n\n"
        "Победители:\n{winners}"
    ),
    "you_are_winner": (
        "🎉 <b>Поздравляем! Вы заняли {position}-е место!</b>\n\n"
        "🏆 Конкурс: {title}\n\n"
        "Для получения приза свяжитесь с админом:\n{admin_contact}"
    ),
    "you_lost": (
        "😔 К сожалению, конкурс <b>{title}</b> завершён.\n\n"
        "На этот раз вам не удалось победить. Участвуйте активнее в следующих конкурсах и займите призовое место! 💪"
    ),

    "stats_text": (
        "📊 <b>Статистика</b>\n\n"
        "👥 Пользователи: {users}\n"
        "🎉 Всего конкурсов: {contests}\n"
        "🟢 Активных: {active}\n"
        "🏆 Завершённых: {finished}"
    ),

    # Avtomatik postlar
    "auto_posts": "📅 Автопосты",
    "auto_post_add": "➕ Добавить пост",
    "auto_post_list": "📋 Список постов",
    "auto_post_send_content": "📨 Отправьте сообщение (текст, фото или видео):",
    "auto_post_send_time": "🕐 Введите время (HH:MM, например: 10:00):",
    "auto_post_saved": "✅ Пост сохранён! Будет отправляться каждый день в {time}.",
    "auto_post_invalid_time": "❌ Неверный формат времени! Введите в виде HH:MM.",
    "auto_post_empty": "📭 Постов пока нет.",
    "auto_post_item": "#{id} — {time} ⏰ | {status}\n{preview}",
    "auto_post_deleted": "✅ Пост удалён!",
    "auto_post_active": "🟢 Активен",
    "auto_post_inactive": "🔴 Остановлен",

    "ask_reaction_required": (
        "👍 Нужно ли участникам ставить реакцию на баннер?\n\n"
        "Если 'Да', победители будут выбраны только среди тех, кто поставил любую реакцию "
        "(кроме 👎💩) на баннер."
    ),
    "reaction_not_done": "❌ Для участия сначала поставьте любую реакцию на баннер конкурса!",

    "admins_btn": "👑 Админы",
    "admins_list": "👑 <b>Список админов</b>\n\nВсего: {count} админов",
    "admins_empty": "👑 Дополнительных админов нет.",
    "admin_add_btn": "➕ Добавить админа",
    "admin_enter_user": "👤 Отправьте ID или @username пользователя:\n\n<i>Пользователь должен был использовать бота.</i>",
    "admin_added": "✅ <b>{name}</b> назначен админом!",
    "admin_removed": "✅ Админ удалён.",
    "admin_not_found": "❌ Пользователь не найден. Возможно, он ещё не пользовался ботом.",
    "admin_already": "⚠️ Этот пользователь уже админ!",
    "admin_is_super": "⚠️ Это главный админ — нельзя удалить.",
    "confirm_remove_admin": "⚠️ Убрать <b>{name}</b> из админов?",

    "export_btn": "📥 Экспорт (CSV)",
    "export_empty": "😔 Участников пока нет.",
    "export_caption": "📥 <b>{title}</b>\nВсего: {count} участников",

    "contest_stats_btn": "📊 Статистика",
    "contest_stats": (
        "📊 <b>Статистика конкурса</b>\n"
        "🏷 <b>{title}</b>\n\n"
        "👥 Участники: <b>{participants}</b>\n"
        "👍 Реакции: <b>{reactions}</b>\n"
        "🏆 Победители: <b>{winners}</b>\n"
        "📊 Статус: {status}\n"
        "📅 Окончание: {end_date}\n"
        "{time_info}\n\n"
        "📈 <b>Последние 7 дней:</b>\n{daily}"
    ),
    "stats_time_left": "⏳ Осталось: <b>{hours} ч {minutes} мин</b>",
    "stats_finished_at": "✅ Завершён: <b>{date}</b>",
    "stats_no_daily": "Нет данных",

    "contest_ending_soon": (
        "⏰ <b>Внимание! Конкурс заканчивается!</b>\n\n"
        "🏆 Конкурс <b>{title}</b> завершится через <b>{minutes} минут</b>!\n\n"
        "У вас ещё есть шанс победить — пригласите друзей! 🚀"
    ),

    "edit_contest": "✏️ Редактировать",
    "edit_choose_field": "✏️ Что хотите изменить?",
    "edit_field_title": "📝 Название",
    "edit_field_description": "📝 Описание",
    "edit_field_prizes": "🎁 Призы",
    "edit_field_winners_count": "🏆 Кол-во победителей",
    "edit_field_end_date": "📅 Дата окончания",
    "edit_field_banner": "🖼 Баннер",
    "edit_enter_title": "📝 Введите новое название:",
    "edit_enter_description": "📝 Введите новое описание:",
    "edit_enter_prizes": "🎁 Введите новые призы:",
    "edit_enter_winners_count": "🏆 Введите новое количество победителей:",
    "edit_enter_end_date": "📅 Введите новую дату окончания:\nФормат: YYYY-MM-DD HH:MM",
    "edit_enter_banner": "🖼 Отправьте новый баннер или нажмите \"⏭ Пропустить\" чтобы убрать:",
    "edit_saved": "✅ Изменение сохранено!",

    "broadcast_select_targets": "📢 Куда отправить сообщение?\n\nВыберите каналы и пользователей, затем нажмите <b>Отправить</b>.",
    "broadcast_no_targets": "⚠️ Выберите хотя бы один адрес!",
    "broadcast_send_btn": "📤 Отправить",
    "broadcast_users_target": "👥 Все пользователи",
    "broadcast_no_channels": "⚠️ Бот не является админом ни в одном канале.",

    "broadcast": "📣 Рассылка",
    "broadcast_send_content": "📨 Отправьте сообщение для рассылки всем пользователям\n(текст, фото или видео):",
    "broadcast_confirm": "📣 Сообщение будет отправлено <b>{count}</b> пользователям.\n\nПодтверждаете?",
    "broadcast_sending": "⏳ Отправка... ({count} пользователей)",
    "broadcast_done": "✅ Доставлено: <b>{success}</b>\n❌ Не доставлено: <b>{failed}</b>",
    "broadcast_confirm_btn": "✅ Отправить",
    "broadcast_cancel_btn": "❌ Отмена",
    "broadcast_cancelled": "❌ Рассылка отменена.",

    "max_reached_notify": "⚠️ Конкурс {id} достиг максимума участников. Используйте /winner для выбора победителей.",
    "winner_command_usage": "Использование: /winner <contest_id>",
    "help_text": (
        "ℹ️ <b>Помощь</b>\n\n"
        "Этот бот предназначен для Telegram-конкурсов.\n\n"
        "<b>Для пользователей:</b>\n"
        "• Смотрите список активных конкурсов\n"
        "• Подписывайтесь на каналы и участвуйте\n"
        "• Станьте победителем!\n\n"
        "<b>Для админов:</b>\n"
        "/admin - Админ-панель\n"
        "/winner <id> - Выбрать победителей"
    ),
}
