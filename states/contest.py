from aiogram.fsm.state import State, StatesGroup


class CreateContest(StatesGroup):
    title = State()
    description = State()
    prizes = State()
    winners_count = State()
    max_participants = State()
    start_date = State()
    end_date = State()
    banner_photo = State()
    reaction_required = State()
    channels = State()


class AnnounceTime(StatesGroup):
    waiting_time = State()


class ScheduledPost(StatesGroup):
    waiting_content = State()
    waiting_time = State()


class Broadcast(StatesGroup):
    waiting_content = State()
    selecting_targets = State()


class EditContest(StatesGroup):
    waiting_value = State()


class AddAdmin(StatesGroup):
    waiting_user = State()
