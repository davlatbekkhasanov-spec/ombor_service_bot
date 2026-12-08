"""Tugmalar."""

from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from storage import STATUSES
from ui import format_duration

REQUEST_TYPES = {
    "call_staff": ("🙋 Запрос обслуживания", "Сервис"),
    "check_client": ("👀 Подойдите к клиенту", "Клиент"),
    "product_order": ("📦 Заказ товара", "Заказ"),
    "info": ("ℹ️ Вопрос", "Вопрос"),
}

INSTANT_TYPES = frozenset({"call_staff", "check_client"})


def _lbl(icon: str, text: str) -> str:
    return f"{icon}  {text}"


def main_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text=_lbl("🙋", "Обслужите"), callback_data="req:call_staff")
    kb.button(text=_lbl("👀", "Подойдите к клиенту"), callback_data="req:check_client")
    kb.button(text=_lbl("📦", "Заказ товара"), callback_data="req:product_order")
    kb.button(text=_lbl("ℹ️", "Вопрос"), callback_data="req:info")
    kb.adjust(2, 1)
    return kb.as_markup()


def back_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text=_lbl("◀️", "Главное меню"), callback_data="menu")
    kb.adjust(1)
    return kb.as_markup()


def group_actions(order_id: int, order: dict, viewer_id: int | None = None) -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    status = order["status"]
    _ = viewer_id  # guruhda klaviatura hammaga bir xil

    if status == "yangi":
        kb.button(text=_lbl("👷", "Я обслуживаю"), callback_data=f"act:{order_id}:band")
        kb.button(text=_lbl("❌", "Отклонить"), callback_data=f"act:{order_id}:rad")
        kb.adjust(2)
    elif status == "jarayonda":
        kb.button(text=_lbl("➕", "Присоединяюсь"), callback_data=f"act:{order_id}:qoshil")
        kb.button(text=_lbl("✔️", "Обслуживание завершено"), callback_data=f"act:{order_id}:tugadi")
        kb.button(text=_lbl("❌", "Отклонить"), callback_data=f"act:{order_id}:rad")
        kb.adjust(2, 1)
    else:
        label = STATUSES.get(status, status)
        if status == "bajarildi":
            label = _lbl("✔️", format_duration(order))
        kb.button(text=label, callback_data="noop")
        kb.adjust(1)
    return kb.as_markup()


def report_menu() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text=_lbl("📊", "Сегодня"), callback_data="report:today")
    kb.button(text=_lbl("👷", "Сотрудники"), callback_data="report:staff")
    kb.button(text=_lbl("📈", "Итого"), callback_data="report:all")
    kb.adjust(3)
    return kb.as_markup()
