import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from config import settings
from keyboards import start_keyboard
from states import LeadForm

logging.basicConfig(level=logging.INFO)

bot = Bot(token=settings.bot_token)
dp = Dispatcher()

SERVICES = [
    "Telegram Bots",
    "Business Automation",
    "Landing Pages",
    "MVP",
    "Web Scraping",
]


@dp.message(CommandStart())
async def start_handler(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Привет. Это demo-бот для сбора заявки. Нажмите 'Оставить заявку', чтобы начать.",
        reply_markup=start_keyboard(),
    )


@dp.message(F.text == "Оставить заявку")
async def begin_form(message: Message, state: FSMContext):
    await state.set_state(LeadForm.name)
    await message.answer("Как вас зовут?")


@dp.message(LeadForm.name)
async def form_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text.strip())
    await state.set_state(LeadForm.contact)
    await message.answer("Оставьте контакт для связи: Telegram, email или телефон.")


@dp.message(LeadForm.contact)
async def form_contact(message: Message, state: FSMContext):
    await state.update_data(contact=message.text.strip())
    await state.set_state(LeadForm.service)
    await message.answer("Какая услуга вас интересует?\n" + "\n".join(f"- {s}" for s in SERVICES))


@dp.message(LeadForm.service)
async def form_service(message: Message, state: FSMContext):
    await state.update_data(service=message.text.strip())
    await state.set_state(LeadForm.description)
    await message.answer("Кратко опишите задачу.")


@dp.message(LeadForm.description)
async def form_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text.strip())
    await state.set_state(LeadForm.budget)
    await message.answer("Какой у вас ориентир по бюджету?")


@dp.message(LeadForm.budget)
async def form_budget(message: Message, state: FSMContext):
    await state.update_data(budget=message.text.strip())
    await state.set_state(LeadForm.deadline)
    await message.answer("Какой желаемый срок или дедлайн?")


@dp.message(LeadForm.deadline)
async def form_deadline(message: Message, state: FSMContext):
    await state.update_data(deadline=message.text.strip())
    data = await state.get_data()
    summary = (
        "Заявка принята в demo-режиме.\n\n"
        f"Имя: {data.get('name')}\n"
        f"Контакт: {data.get('contact')}\n"
        f"Услуга: {data.get('service')}\n"
        f"Задача: {data.get('description')}\n"
        f"Бюджет: {data.get('budget')}\n"
        f"Дедлайн: {data.get('deadline')}\n\n"
        f"Demo-уведомление менеджеру: {settings.manager_target}"
    )
    await message.answer(summary, reply_markup=start_keyboard())
    await state.clear()


async def main():
    if not settings.bot_token:
        raise RuntimeError("BOT_TOKEN is not set in environment")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
