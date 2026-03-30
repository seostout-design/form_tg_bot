from aiogram.fsm.state import StatesGroup, State


class LeadForm(StatesGroup):
    name = State()
    contact = State()
    service = State()
    description = State()
    budget = State()
    deadline = State()
