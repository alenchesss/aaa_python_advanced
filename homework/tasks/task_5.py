import asyncio
from typing import Coroutine


async def limit_execution_time(
    coro: Coroutine, max_execution_time: float
) -> None:
    """Отменяет операцию при превышении заданного времени"""
    await limit_execution_time_many(
        coro, max_execution_time=max_execution_time
    )


async def limit_execution_time_many(
    *coros: Coroutine, max_execution_time: float
) -> None:
    """Выполняет операции конкурентно и отменяет их по истечении времени"""
    tasks = [asyncio.create_task(coro) for coro in coros]
    if not tasks:
        return
    try:
        done, pending = await asyncio.wait(tasks, timeout=max_execution_time)
        for task in pending:
            task.cancel()
        await asyncio.gather(*pending, return_exceptions=True)
        for task in done:
            task.result()
    finally:
        for task in tasks:
            if not task.done():
                task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
