import asyncio
from dataclasses import dataclass
from typing import Awaitable


@dataclass
class Ticket:
    """Хранит часть сообщения и её положение"""

    number: int
    key: str


async def coroutines_execution_order(coros: list[Awaitable[Ticket]]) -> str:
    """Получает билеты и объединяет их ключи в порядке номеров"""
    tickets = await asyncio.gather(*coros)
    ordered = sorted(tickets, key=lambda ticket: ticket.number)
    return ''.join(ticket.key for ticket in ordered)
