import asyncio
from collections.abc import Callable, Coroutine
from typing import Any


async def await_my_func(
    f: Callable[..., Coroutine] | asyncio.Task | Coroutine,
) -> Any:
    """Ожидает асинхронную операцию и возвращает её результат"""
    if isinstance(f, (asyncio.Task, Coroutine)):
        return await f
    if callable(f):
        return await f()
    raise ValueError('invalid argument')
