TEXTS = {
    "start": "👋 Hello, {name}!\n\nWelcome to the contest bot!",
    "choose_language": "🌐 Choose your language:",
    "language_changed": "✅ Language changed to English!",
    "main_menu": "🏠 Main menu",
    "back": "◀️ Back",
    "cancel": "❌ Cancel",
    "cancelled": "❌ Cancelled",
    "skip": "⏭ Skip",
    "done": "✅ Done",
    "yes": "✅ Yes",
    "no": "❌ No",

    "active_contests": "🎉 Active contests",
    "my_contests": "📋 My contests",
    "change_language": "🌐 Change language",
    "help": "ℹ️ Help",

    "no_active_contests": "😔 No active contests yet.",
    "contest_info": (
        "🎉 <b>{title}</b>\n\n"
        "📝 {description}\n\n"
        "🎁 <b>Prizes:</b>\n{prizes}\n\n"
        "🏆 <b>Winners count:</b> {winners_count}\n"
        "👥 <b>Participants:</b> {participants}{max_part}\n"
        "📅 <b>Start:</b> {start_date}\n"
        "📅 <b>End:</b> {end_date}"
    ),
    "join_contest": "✅ Participate",
    "share_btn": "📤 Share",
    "already_joined": "✅ You are already participating!",
    "joined_success": "🎉 Congratulations! You are participating!",
    "not_subscribed": (
        "❌ To participate, please subscribe to these channels:\n\n{channels}\n\n"
        "After subscribing, click \"🔄 Check\"."
    ),
    "check_subscription": "🔄 Check",
    "contest_not_active": "❌ This contest is not active.",
    "contest_full": "❌ Maximum participants reached!",

    "admin_panel": "👑 <b>Admin panel</b>",
    "create_contest": "➕ Create contest",
    "manage_contests": "📋 Manage contests",
    "statistics": "📊 Statistics",
    "not_admin": "❌ You are not an admin!",

    "enter_title": "📝 Enter contest title:",
    "enter_description": "📝 Enter contest description:",
    "enter_prizes": "🎁 Enter prizes (e.g., 1st: iPhone, 2nd: AirPods):",
    "enter_winners_count": "🏆 Enter number of winners (e.g., 3):",
    "enter_max_participants": (
        "👥 Enter maximum participants (e.g., 1000)\n"
        "Or click \"⏭ Skip\" for unlimited:"
    ),
    "enter_start_date": (
        "📅 Enter start date.\n"
        "Format: YYYY-MM-DD HH:MM\n"
        "Example: 2026-05-01 10:00"
    ),
    "enter_end_date": (
        "📅 Enter end date.\n"
        "Format: YYYY-MM-DD HH:MM\n"
        "Example: 2026-05-10 18:00"
    ),
    "invalid_date": "❌ Invalid date format! Try again.",
    "invalid_number": "❌ Please enter a number!",
    "enter_banner_photo": (
        "🖼 Send an image for the contest.\n"
        "Or press \"⏭ Skip\" to skip."
    ),
    "add_channels": (
        "📢 Now add required channels.\n\n"
        "Bot must be <b>admin</b> in the channel!\n\n"
        "Send channel @username or invite link.\n"
        "Send /done to finish."
    ),
    "channel_added": "✅ Channel added: {title}\n\nAdd more or press /done.",
    "channel_error": "❌ Failed to add channel. Make sure bot is admin there.",
    "contest_created": (
        "✅ <b>Contest created!</b>\n\n"
        "ID: <code>{id}</code>\n"
        "Title: {title}\n\n"
        "Click \"🚀 Start\" to launch."
    ),
    "start_contest": "🚀 Start contest",
    "contest_started": "🎉 Contest started! ID: {id}",
    "already_started": "⚠️ Contest already started!",

    "select_contest": "📋 Select contest:",
    "contest_status_draft": "📝 Draft",
    "contest_status_active": "🟢 Active",
    "contest_status_finished": "🔴 Finished",
    "contest_status_cancelled": "⚫️ Cancelled",
    "manage_buttons_start": "🚀 Start",
    "manage_buttons_finish": "🏁 Finish",
    "manage_buttons_winners": "🎲 Pick winners",
    "manage_buttons_participants": "👥 Participants",
    "manage_buttons_delete": "🗑 Delete",
    "confirm_delete": "⚠️ Really delete?",
    "deleted": "✅ Deleted!",
    "manage_buttons_announce": "🕐 Daily announce time",
    "enter_announce_time": "🕐 At what time should the banner be sent daily?\nFormat: HH:MM (e.g., 10:00)",
    "announce_time_set": "✅ Daily announcement set to {time}!",
    "announce_time_invalid": "❌ Invalid format! Enter in HH:MM format (e.g., 10:00)",

    "no_participants": "😔 No participants!",
    "winners_selected": "🎉 <b>Winners selected!</b>\n\n{winners}",
    "winner_line": "{position}. {name} (@{username}) — ID: <code>{user_id}</code>",
    "winner_no_username": "{position}. {name} — ID: <code>{user_id}</code>",
    "contest_finished_notify": (
        "🏆 <b>Contest finished!</b>\n\n"
        "Contest: {title}\n\n"
        "Winners:\n{winners}"
    ),
    "you_are_winner": (
        "🎉 <b>Congratulations! You took {position}th place!</b>\n\n"
        "🏆 Contest: {title}\n\n"
        "To claim your prize, contact the admin:\n{admin_contact}"
    ),
    "you_lost": (
        "😔 Unfortunately, the contest <b>{title}</b> has ended.\n\n"
        "You didn't win this time. Participate more actively in the next contests and claim a prize! 💪"
    ),

    "stats_text": (
        "📊 <b>Statistics</b>\n\n"
        "👥 Users: {users}\n"
        "🎉 Total contests: {contests}\n"
        "🟢 Active: {active}\n"
        "🏆 Finished: {finished}"
    ),

    # Auto posts
    "auto_posts": "📅 Auto posts",
    "auto_post_add": "➕ Add post",
    "auto_post_list": "📋 Posts list",
    "auto_post_send_content": "📨 Send the message (text, photo or video):",
    "auto_post_send_time": "🕐 Enter time (HH:MM, e.g.: 10:00):",
    "auto_post_saved": "✅ Post saved! Will be sent every day at {time}.",
    "auto_post_invalid_time": "❌ Invalid time format! Enter in HH:MM format.",
    "auto_post_empty": "📭 No posts yet.",
    "auto_post_item": "#{id} — {time} ⏰ | {status}\n{preview}",
    "auto_post_deleted": "✅ Post deleted!",
    "auto_post_active": "🟢 Active",
    "auto_post_inactive": "🔴 Stopped",

    "ask_reaction_required": (
        "👍 Should participants react to the banner to be eligible?\n\n"
        "If 'Yes', winners will only be chosen from users who reacted (any emoji except 👎💩) to the banner."
    ),
    "reaction_not_done": "❌ To participate, first react to the contest banner with any emoji!",

    "admins_btn": "👑 Admins",
    "admins_list": "👑 <b>Admins list</b>\n\nTotal: {count} admins",
    "admins_empty": "👑 No additional admins.",
    "admin_add_btn": "➕ Add admin",
    "admin_enter_user": "👤 Send the user's ID or @username:\n\n<i>The user must have used the bot before.</i>",
    "admin_added": "✅ <b>{name}</b> is now an admin!",
    "admin_removed": "✅ Admin removed.",
    "admin_not_found": "❌ User not found. They may not have used the bot yet.",
    "admin_already": "⚠️ This user is already an admin!",
    "admin_is_super": "⚠️ This is the main admin — cannot remove.",
    "confirm_remove_admin": "⚠️ Remove <b>{name}</b> from admins?",

    "export_btn": "📥 Export (CSV)",
    "export_empty": "😔 No participants yet.",
    "export_caption": "📥 <b>{title}</b>\nTotal: {count} participants",

    "contest_stats_btn": "📊 Statistics",
    "contest_stats": (
        "📊 <b>Contest statistics</b>\n"
        "🏷 <b>{title}</b>\n\n"
        "👥 Participants: <b>{participants}</b>\n"
        "👍 Reactions: <b>{reactions}</b>\n"
        "🏆 Winners: <b>{winners}</b>\n"
        "📊 Status: {status}\n"
        "📅 End date: {end_date}\n"
        "{time_info}\n\n"
        "📈 <b>Last 7 days:</b>\n{daily}"
    ),
    "stats_time_left": "⏳ Time left: <b>{hours}h {minutes}m</b>",
    "stats_finished_at": "✅ Finished: <b>{date}</b>",
    "stats_no_daily": "No data",

    "contest_ending_soon": (
        "⏰ <b>Heads up! Contest is ending soon!</b>\n\n"
        "🏆 Contest <b>{title}</b> ends in <b>{minutes} minutes</b>!\n\n"
        "You still have a chance to win — invite your friends! 🚀"
    ),

    "edit_contest": "✏️ Edit",
    "edit_choose_field": "✏️ What would you like to change?",
    "edit_field_title": "📝 Title",
    "edit_field_description": "📝 Description",
    "edit_field_prizes": "🎁 Prizes",
    "edit_field_winners_count": "🏆 Winners count",
    "edit_field_end_date": "📅 End date",
    "edit_field_banner": "🖼 Banner",
    "edit_enter_title": "📝 Enter new title:",
    "edit_enter_description": "📝 Enter new description:",
    "edit_enter_prizes": "🎁 Enter new prizes:",
    "edit_enter_winners_count": "🏆 Enter new winners count:",
    "edit_enter_end_date": "📅 Enter new end date:\nFormat: YYYY-MM-DD HH:MM",
    "edit_enter_banner": "🖼 Send new banner image or press \"⏭ Skip\" to remove it:",
    "edit_saved": "✅ Change saved!",

    "broadcast_select_targets": "📢 Where should the message be sent?\n\nSelect channels and users, then press <b>Send</b>.",
    "broadcast_no_targets": "⚠️ Select at least one target!",
    "broadcast_send_btn": "📤 Send",
    "broadcast_users_target": "👥 All users",
    "broadcast_no_channels": "⚠️ Bot is not an admin in any channel.",

    "broadcast": "📣 Broadcast",
    "broadcast_send_content": "📨 Send the message to broadcast to all users\n(text, photo or video):",
    "broadcast_confirm": "📣 Message will be sent to <b>{count}</b> users.\n\nConfirm?",
    "broadcast_sending": "⏳ Sending... ({count} users)",
    "broadcast_done": "✅ Delivered: <b>{success}</b>\n❌ Failed: <b>{failed}</b>",
    "broadcast_confirm_btn": "✅ Send",
    "broadcast_cancel_btn": "❌ Cancel",
    "broadcast_cancelled": "❌ Broadcast cancelled.",

    "max_reached_notify": "⚠️ Contest {id} reached max participants. Use /winner to pick winners.",
    "winner_command_usage": "Usage: /winner <contest_id>",
    "help_text": (
        "ℹ️ <b>Help</b>\n\n"
        "This bot is for Telegram contests.\n\n"
        "<b>For users:</b>\n"
        "• Browse active contests\n"
        "• Subscribe to channels and participate\n"
        "• Become a winner!\n\n"
        "<b>For admins:</b>\n"
        "/admin - Admin panel\n"
        "/winner <id> - Pick winners"
    ),
}
